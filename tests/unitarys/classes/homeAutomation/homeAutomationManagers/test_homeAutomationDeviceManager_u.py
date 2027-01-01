"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.coverControllers.coverController import CoverController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.thermostatControllers.thermostatController import ThermostatController
from globalValues import BUTTON_SHORT_PRESS
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightBulb import LightBulb
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.remoteController import RemoteController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.relay import Relay
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from classes.homeAutomation.protocolDevices.zwaveDevice import ZwaveDevice
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testDevices import *

class Test_homeAutomationDeviceManager_u(DevicesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceManager

            heritage:
                DevicesTests
                CommonClassTests_u

            attributes:
                manager: class to test, with a lamp and a relay which answer
                receivedEvents: events received by the on_event of the manager

            test list (in addition to the inherited tests):
                creation
                open
                load_devices
                damaged record
                get methods
                get_waiting_devices
                add_device
                add_device refused
                remove_device
                update_device
                update_device refused
                save_device
                add_device_value
                remove_device_value
                request_value
                request_value refused
                cancel_request
                confirm_value
                reachability
                unknown device and unknown value
                locked manager
                forgotten order of a cover
                role which follows the type of a cover
                wanted temperature of a place
                event classes of the mother
                get_event_classes
                get_event_text
                __str__
                right needed by an order
    """

    coreClass = HomeAutomationDeviceManager

    def setUp(self):
        DevicesTests.setUp(self)
        self.manager = self.create_domicile()
        self.instance = self.manager

    def refuse_writing(self):
        """
            method used for simulate a memory card which can not be written
        """
        return mock.patch.multiple(self.manager._elementStorage, save_element=mock.Mock(return_value=False), remove_element=mock.Mock(return_value=False))

    def test_creation(self):
        manager = HomeAutomationDeviceManager()
        assert (manager.devicesCount, manager.get_devices(), manager.is_available()) == (0, [], False)

        with self.assertRaises(TypeError):
            HomeAutomationDeviceManager(logFilePath=1)

        with self.assertRaises(PermissionError):
            self.manager.devicesCount = 1

    def test_open(self):
        manager = HomeAutomationDeviceManager(readOnly=False)
        assert manager.open(None) == False
        assert HomeAutomationDeviceManager().open(ElementStorage(readOnly=False)) == False
        assert manager.load_devices() == False

        # the two managers have the same storage: the second one finds the devices
        assert manager.open(self.manager._elementStorage) == True
        assert [device.homeAutomationDeviceName for device in manager.get_devices()] == ["Door", "lamp"]
        assert manager.get_device(self.lamp.uuid) is not self.lamp

    def test_load_devices(self):
        assert self.manager.confirm_value(self.lamp.uuid, "brightness", 20) == True
        assert self.manager.request_value(self.lamp.uuid, "brightness", 50) == True
        assert self.manager.save_device(self.lamp.uuid) == True
        assert self.manager.load_devices() == True
        lamp = self.manager.get_device(self.lamp.uuid)
        assert (lamp.homeAutomationDeviceIsReachable, lamp.get_waiting_values(), lamp.get_value("brightness").homeAutomationDeviceValueConfirmed) == (False, [], 20)

        # storage which can not be read: the devices do not change
        with mock.patch.object(self.manager._elementStorage, "read_elements", return_value=None):
            assert self.manager.load_devices() == False
        assert self.manager.get_device(self.lamp.uuid) is lamp
        assert self.receivedEvents[-1].subEvent == "storage not read"

    def test_damaged_record(self):
        assert self.manager._elementStorage.save_element({"uuid": "damaged"}) == True
        assert self.manager.load_devices() == True
        assert (self.manager.devicesCount, self.get_events_names()) == (2, ["FailedLoadHomeAutomationDevice"])

        # nothing is lost: it is still in the storage
        assert self.manager.save_devices() == True
        assert len(self.manager._elementStorage.read_elements()) == 3

    def test_get_methods(self):
        assert self.manager.devicesCount == 2
        assert self.manager.get_devices() == [self.relay, self.lamp]
        assert self.manager.get_device(self.lamp.uuid) is self.lamp
        assert self.manager.get_device("unknown") is self.manager.get_device(None) is None
        assert self.manager.find_devices({"homeAutomationDeviceRole": HOME_AUTOMATION_ROLE_LIGHTING}) == [self.lamp]
        assert self.manager.find_devices(None) == []

    def test_get_waiting_devices(self):
        assert self.manager.get_waiting_devices() == []
        assert self.manager.request_value(self.lamp.uuid, "brightness", 50) == True
        assert self.manager.get_waiting_devices() == self.manager.get_waiting_devices("zwave") == [self.lamp]
        assert self.manager.get_waiting_devices("gpio") == []

    def test_add_device(self):
        device = HomeAutomationDevice(homeAutomationDeviceName="fan", readOnly=False)
        assert self.manager.add_device(device) == True
        assert self.manager.get_device(device.uuid) is device
        assert [type(event) for event in self.receivedEvents] == [self.manager.get_event_classes()["registered"]]
        assert (self.receivedEvents[0].targetHomeAutomationDeviceName, self.receivedEvents[0].targetClassUuid) == ("fan", device.uuid)
        assert device.uuid in [record["uuid"] for record in self.manager._elementStorage.read_elements()]

    def test_add_device_refused(self):
        notConform = HomeAutomationDevice(readOnly=False)
        notConform._homeAutomationDeviceName = 1

        for device, name in [(None, "FailedRegisterHomeAutomationDevice"), (notConform, "FailedRegisterHomeAutomationDevice"), (HomeAutomationDevice(), "FailedRegisterHomeAutomationDevice"), (self.lamp, "HomeAutomationDeviceAlreadyExists"), (self.create_lamp(), "HomeAutomationDeviceAlreadyExists")]:
            assert self.manager.add_device(device) == False
            assert self.get_events_names() == [name]

        with self.refuse_writing():
            assert self.manager.add_device(HomeAutomationDevice(readOnly=False)) == False
        assert (self.receivedEvents[0].subEvent, self.manager.devicesCount) == ("device not saved", 2)

        # without storage
        manager = HomeAutomationDeviceManager(readOnly=False)
        assert manager.add_device(HomeAutomationDevice(readOnly=False)) == False

    def test_remove_device(self):
        with self.refuse_writing():
            assert self.manager.remove_device(self.lamp.uuid) == False
        assert (self.get_events_names(), self.manager.devicesCount) == (["FailedUnregisterHomeAutomationDevice"], 2)
        assert self.manager.remove_device(self.lamp.uuid) == True
        assert (self.get_events_names(), self.manager.get_devices()) == (["HomeAutomationDeviceUnregistered"], [self.relay])
        assert len(self.manager._elementStorage.read_elements()) == 1

    def test_update_device(self):
        assert self.manager.update_device(self.lamp.uuid, {"homeAutomationDeviceName": "big lamp", "homeAutomationDeviceRole": HOME_AUTOMATION_ROLE_LIGHTING, "homeAutomationDeviceAddress": "8", "tags": ["old"]}) == True
        event = self.receivedEvents[0]
        assert type(event).__name__ == "HomeAutomationDeviceUpdated"

        # only what changed, without the address
        assert event.extraData == {"oldValues": {"homeAutomationDeviceName": "lamp"}, "newValues": {"homeAutomationDeviceName": "big lamp"}}
        assert (self.lamp.homeAutomationDeviceName, self.lamp.homeAutomationDeviceAddress) == ("big lamp", "8")
        assert self.manager.load_devices() == True
        assert self.manager.get_device(self.lamp.uuid).homeAutomationDeviceName == "big lamp"

    def test_update_device_refused(self):
        relayAddress = {"homeAutomationDeviceProtocolName": "gpio", "homeAutomationDeviceAddress": RELAY_ADDRESS}

        for updateData, subEvent in [(None, "value not conform"), ({"homeAutomationDeviceName": "other", "homeAutomationDeviceRole": 1}, "TypeError"), (relayAddress, "another device has the same address")]:
            assert self.manager.update_device(self.lamp.uuid, updateData) == False
            assert (self.receivedEvents[-1].subEvent, self.get_events_names()) == (subEvent, ["FailedUpdateHomeAutomationDevice"])

        with self.refuse_writing():
            assert self.manager.update_device(self.lamp.uuid, {"homeAutomationDeviceName": "other"}) == False
        assert self.receivedEvents[-1].subEvent == "device not saved"

        # the device did not change
        assert (self.lamp.homeAutomationDeviceName, self.lamp.homeAutomationDeviceAddress, self.lamp.homeAutomationDeviceProtocolName) == ("lamp", LAMP_ADDRESS, "zwave")

    def test_save_device(self):
        assert self.manager.save_device(self.lamp.uuid) == True
        assert self.manager.save_devices() == True
        assert self.get_events_names() == ["HomeAutomationDeviceSaved"] * 3

        with self.refuse_writing():
            assert self.manager.save_devices() == False
        assert self.get_events_names() == ["FailedSaveHomeAutomationDevice"] * 2

    def test_add_device_value(self):
        value = HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="on", readOnly=False)

        with self.refuse_writing():
            assert self.manager.add_device_value(self.lamp.uuid, value) == False
        assert self.lamp.have_value("on") == False
        assert self.manager.add_device_value(self.lamp.uuid, value) == True
        assert self.lamp.get_value("on") is value
        assert [event.homeAutomationDeviceValueKey for event in self.receivedEvents] == ["on", "on"]
        assert self.manager.add_device_value(self.lamp.uuid, value) == self.manager.add_device_value(self.lamp.uuid, None) == False
        assert self.get_events_names() == ["FailedAddHomeAutomationDeviceValue", "HomeAutomationDeviceValueAdded", "FailedAddHomeAutomationDeviceValue", "FailedAddHomeAutomationDeviceValue"]

    def test_remove_device_value(self):
        with self.refuse_writing():
            assert self.manager.remove_device_value(self.lamp.uuid, "brightness") == False
        assert [value.homeAutomationDeviceValueKey for value in self.lamp.homeAutomationDeviceValues] == ["brightness", "power"]
        assert self.manager.remove_device_value(self.lamp.uuid, "brightness") == True
        assert self.lamp.have_value("brightness") == False
        self.lamp.readOnly = True
        assert self.manager.remove_device_value(self.lamp.uuid, "power") == False
        assert self.get_events_names() == ["FailedRemoveHomeAutomationDeviceValue", "HomeAutomationDeviceValueRemoved", "FailedRemoveHomeAutomationDeviceValue"]

    def test_request_value(self):
        assert self.manager.confirm_value(self.lamp.uuid, "brightness", 20) == True
        assert self.manager.request_value(self.lamp.uuid, "brightness", 50) == True
        event = self.receivedEvents[-1]
        assert (type(event).__name__, event.oldValue, event.newValue, event.targetHomeAutomationDeviceName) == ("HomeAutomationDeviceValueRequested", 20, 50, "lamp")
        assert self.lamp.get_value("brightness").homeAutomationDeviceValueRequested == 50

    def test_request_value_refused(self):
        lamp = self.lamp.uuid

        for key, content, name in [("brightness", 100, "HomeAutomationDeviceValueRequestNotConform"), ("brightness", [], "HomeAutomationDeviceValueRequestNotConform"), ("power", 10, "HomeAutomationDeviceValueNotWritable")]:
            assert self.manager.request_value(lamp, key, content) == False
            assert self.get_events_names() == [name]

        self.lamp.isActive = False
        assert self.manager.request_value(lamp, "brightness", 50) == False
        self.lamp.isActive = True
        self.lamp.get_value("brightness").readOnly = True
        assert self.manager.request_value(lamp, "brightness", 50) == False
        assert self.get_events_names() == ["FailedRequestHomeAutomationDeviceValue"] * 2

        assert self.manager.set_device_unreachable(self.relay.uuid) == True
        assert self.manager.request_value(self.relay.uuid, "open", True) == False
        assert self.receivedEvents[-1].homeAutomationDeviceValueKey == "open"
        assert self.get_events_names() == ["HomeAutomationDeviceUnreachable", "HomeAutomationDeviceNotReachable"]
        assert self.manager.get_waiting_devices() == []

    def test_cancel_request(self):
        assert self.manager.cancel_request(self.lamp.uuid, "brightness") == False
        self.manager.request_value(self.lamp.uuid, "brightness", 50)
        assert self.manager.cancel_request(self.lamp.uuid, "brightness") == True
        assert (self.receivedEvents[-1].oldValue, self.receivedEvents[-1].newValue) == (50, None)
        assert self.get_events_names() == ["HomeAutomationDeviceValueRequested", "HomeAutomationDeviceValueRequestCancelled"]
        assert self.manager.get_waiting_devices() == []

    def test_confirm_value(self):
        lamp = self.lamp.uuid
        assert self.manager.confirm_value(lamp, "brightness", 20) == True
        assert (self.receivedEvents[-1].oldValue, self.receivedEvents[-1].newValue) == (None, 20)
        assert self.manager.confirm_value(lamp, "brightness", 20) == True
        assert self.get_events_names() == ["HomeAutomationDeviceValueChanged"]

        self.manager.request_value(lamp, "brightness", 50)
        # the lamp goes through another content before the one asked
        assert self.manager.confirm_value(lamp, "brightness", 35) == self.manager.confirm_value(lamp, "brightness", 50) == True
        assert (self.receivedEvents[-1].oldValue, self.receivedEvents[-1].newValue) == (35, 50)
        assert self.get_events_names() == ["HomeAutomationDeviceValueRequested", "HomeAutomationDeviceValueChanged", "HomeAutomationDeviceValueConfirmed"]

        assert self.manager.confirm_value(lamp, "brightness", "text") == False
        assert self.get_events_names() == ["FailedConfirmHomeAutomationDeviceValue"]

        # a device which gives a content answers
        self.manager.set_device_unreachable(lamp)
        assert self.manager.confirm_value(lamp, "brightness", 50) == True
        assert self.get_events_names() == ["HomeAutomationDeviceUnreachable", "HomeAutomationDeviceReachable"]

    def test_state_events(self):
        bulb = LightBulb(homeAutomationDeviceName="bulb", readOnly=False)
        remote = RemoteController(buttonsCount=2, homeAutomationDeviceName="remote", readOnly=False)
        for device in [bulb, remote]:
            assert self.manager.add_device(device) == self.manager.set_device_reachable(device.uuid) == True
        self.get_events_names()

        # the state is asked, then confirmed: the event of the value, and the one which says more
        assert self.manager.request_value(bulb.uuid, "on", True) == self.manager.confirm_value(bulb.uuid, "on", True) == True
        assert self.receivedEvents[-1].homeAutomationDeviceValueKey == "on"
        assert self.get_events_names() == ["HomeAutomationDeviceValueRequested", "HomeAutomationDeviceValueConfirmed", "HomeAutomationDeviceTurnedOn"]
        assert self.manager.confirm_value(bulb.uuid, "on", True) == True
        assert self.get_events_names() == []
        assert self.manager.confirm_value(bulb.uuid, "on", False) == self.manager.confirm_value(bulb.uuid, "brightness", 20) == True
        assert self.get_events_names() == ["HomeAutomationDeviceValueChanged", "HomeAutomationDeviceTurnedOff", "HomeAutomationDeviceValueChanged"]

        # the same button pressed twice: two events, the value only changed one time
        for gestureNumber in range(2):
            assert self.manager.confirm_value(remote.uuid, "button2", BUTTON_SHORT_PRESS) == True
            assert (self.receivedEvents[-1].homeAutomationDeviceValueKey, self.receivedEvents[-1].subEvent) == ("button2", BUTTON_SHORT_PRESS)
        assert self.get_events_names() == ["HomeAutomationDeviceValueChanged", "HomeAutomationDeviceButtonPressed", "HomeAutomationDeviceButtonPressed"]

    def test_secret_state_has_no_state_event(self):
        bulb = LightBulb(readOnly=False)
        bulb.get_value("on").homeAutomationDeviceValueIsSecret = True
        assert self.manager.add_device(bulb) == self.manager.set_device_reachable(bulb.uuid) == True
        self.get_events_names()
        assert self.manager.confirm_value(bulb.uuid, "on", True) == True
        assert self.get_events_names() == ["HomeAutomationDeviceValueChanged"]

    def test_state_events_failures(self):
        # an error of a mod, or an unknown name of event, does not stop the manager
        for badResult in [{"side_effect": RuntimeError()}, {"return_value": ["unknownEvent"]}, {"return_value": None}]:
            with mock.patch.object(self.lamp, "get_state_events", **badResult):
                assert self.manager.emit_state_events(self.lamp, self.lamp.get_value("brightness"), None) == False

        with mock.patch.object(self.lamp, "get_state_events", return_value=["turnedOn"]), mock.patch.object(self.manager, "emit_event", return_value=False):
            assert self.manager.emit_state_events(self.lamp, self.lamp.get_value("brightness"), None) == False
            assert self.manager.confirm_value(self.lamp.uuid, "brightness", 5) == True

    def create_double_relay(self):
        """
            method used for add to the manager a device with two relays
        """
        self.kitchen = Relay(homeAutomationDeviceName="kitchen", readOnly=False)
        self.hall = Relay(homeAutomationDeviceName="hall", readOnly=False)
        self.double = MultiDevice(multiDeviceParts=[self.kitchen, self.hall], homeAutomationDeviceName="double relay", homeAutomationDevicePlaceId="cupboard", homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceAddress="12", readOnly=False)
        assert self.manager.add_device(self.double) == self.manager.set_device_reachable(self.hall.uuid) == True
        self.get_events_names()

    def test_search_parts(self):
        self.create_double_relay()
        assert (self.manager.get_device(self.hall.uuid) is self.hall, self.manager.get_multi_device(self.hall.uuid) is self.double) == (True, True)
        assert (self.manager.get_multi_device(self.double.uuid), self.manager.get_multi_device("unknown")) == (None, None)
        # only one real device
        assert self.manager.devicesCount == len(self.manager.get_devices()) == 3
        assert self.manager.get_devices_and_parts() == [self.relay, self.double, self.hall, self.kitchen, self.lamp]
        assert self.manager.find_devices({"homeAutomationDeviceProtocolName": "zwave", "homeAutomationDevicePlaceId": "cupboard"}) == [self.double, self.hall, self.kitchen]

    def test_values_of_a_part(self):
        self.create_double_relay()
        assert self.manager.request_value(self.hall.uuid, "on", True) == True
        assert self.manager.get_waiting_devices("zwave") == [self.hall]
        event = self.receivedEvents[-1]
        assert (event.targetHomeAutomationDeviceUuid, event.extraData) == (self.hall.uuid, {"multiDeviceUuid": self.double.uuid, "multiDeviceName": "double relay"})

        # a part gives a sign: the whole device answers, with only one event
        assert self.manager.set_device_unreachable(self.double.uuid) == True
        assert self.kitchen.homeAutomationDeviceIsReachable == False
        assert self.manager.confirm_value(self.hall.uuid, "on", True) == True
        assert self.double.homeAutomationDeviceIsReachable == self.kitchen.homeAutomationDeviceIsReachable == True
        assert self.get_events_names() == ["HomeAutomationDeviceValueRequested", "HomeAutomationDeviceUnreachable", "HomeAutomationDeviceReachable", "HomeAutomationDeviceValueConfirmed", "HomeAutomationDeviceTurnedOn"]
        assert self.manager.set_device_unreachable(self.hall.uuid) == True
        assert self.double.homeAutomationDeviceIsReachable == False

        # the device is disabled: its parts too
        self.manager.set_device_reachable(self.double.uuid)
        assert self.manager.update_device(self.double.uuid, {"isActive": False}) == True
        self.get_events_names()
        assert self.manager.request_value(self.hall.uuid, "on", False) == False
        assert self.get_events_names() == ["FailedRequestHomeAutomationDeviceValue"]

    def test_update_a_part(self):
        self.create_double_relay()
        assert self.manager.update_device(self.hall.uuid, {"homeAutomationDeviceName": "stairs", "homeAutomationDeviceProtocolName": "gpio"}) == True
        # the protocol is the one of the real device
        assert (self.hall.homeAutomationDeviceName, self.hall.homeAutomationDeviceProtocolName) == ("stairs", "zwave")
        assert self.receivedEvents[-1].extraData["multiDeviceName"] == "double relay"
        assert self.get_events_names() == ["HomeAutomationDeviceUpdated"]

        # refused change: the parts take back their informations too
        with mock.patch.object(self.manager, "save_record", return_value=False):
            assert self.manager.update_device(self.double.uuid, {"homeAutomationDevicePlaceId": "garage"}) == False
        assert self.double.homeAutomationDevicePlaceId == self.hall.homeAutomationDevicePlaceId == "cupboard"

        assert self.manager.update_device(self.double.uuid, {"multiDeviceParts": [self.hall, self.lamp]}) == False
        assert self.receivedEvents[-1].subEvent == "part already known"
        assert self.double.multiDeviceParts == [self.kitchen, self.hall]

    def test_add_and_remove_part(self):
        self.create_double_relay()
        bulb = LightBulb(homeAutomationDeviceName="bulb", readOnly=False)
        assert self.manager.add_part(self.double.uuid, bulb) == True
        assert (self.receivedEvents[-1].subEvent, bulb.homeAutomationDeviceProtocolName) == ("bulb", "zwave")
        assert self.manager.remove_part(self.double.uuid, bulb.uuid) == True
        assert self.receivedEvents[-1].subEvent == "bulb"
        # a part is removed from its device, the device stays
        assert self.manager.remove_device(self.kitchen.uuid) == True
        assert (self.double.multiDeviceParts, self.manager.devicesCount) == ([self.hall], 3)
        assert self.get_events_names() == ["HomeAutomationDevicePartAdded", "HomeAutomationDevicePartRemoved", "HomeAutomationDevicePartRemoved"]

    def test_add_and_remove_part_refused(self):
        self.create_double_relay()
        for deviceUuid, part, failure in [(self.lamp.uuid, Relay(), "not a multi device"), (self.double.uuid, "bad", "part not conform"), (self.double.uuid, self.lamp, "part already known"), (self.double.uuid, self.hall, "part already known"), (self.double.uuid, MultiDevice(), "part not accepted, or device locked")]:
            assert self.manager.add_part(deviceUuid, part) == False
            assert self.receivedEvents[-1].subEvent == failure
        for deviceUuid, partUuid in [(self.lamp.uuid, "unknown"), (self.double.uuid, "unknown"), (self.double.uuid, self.double.uuid)]:
            assert self.manager.remove_part(deviceUuid, partUuid) == False
            assert self.receivedEvents[-1].subEvent == "part unknown"

        with mock.patch.object(self.manager, "save_record", return_value=False):
            assert self.manager.add_part(self.double.uuid, Relay()) == self.manager.remove_part(self.double.uuid, self.hall.uuid) == False
        assert self.double.multiDeviceParts == [self.kitchen, self.hall]
        self.double.lock()
        assert self.manager.remove_part(self.double.uuid, self.hall.uuid) == False
        assert self.receivedEvents[-1].subEvent == "device locked"
        assert set(self.get_events_names()) == {"FailedAddHomeAutomationDevicePart", "FailedRemoveHomeAutomationDevicePart"}

        assert self.manager.add_part("unknown", Relay()) == self.manager.remove_part("unknown", "unknown") == False
        assert self.get_events_names() == ["HomeAutomationDeviceNotFound"] * 2

        # a known device can not come back inside another one
        assert self.manager.add_device(MultiDevice(multiDeviceParts=[self.hall], readOnly=False)) == self.manager.add_device(self.hall) == False
        assert self.get_events_names() == ["HomeAutomationDeviceAlreadyExists"] * 2

    def test_set_protocol_device(self):
        zwaveDevice = ZwaveDevice(readOnly=False)
        double = MultiDevice(multiDeviceParts=[Relay()], homeAutomationDeviceName="double relay", readOnly=False)
        assert self.manager.add_device(double) == True
        assert self.manager.set_protocol_device(double.uuid, zwaveDevice) == True
        # the device and its parts take the protocol
        assert double.homeAutomationDeviceProtocolName == double.multiDeviceParts[0].homeAutomationDeviceProtocolName == "zwave"
        event = self.receivedEvents[-1]
        assert (event.targetProtocolDeviceProtocolName, event.extraData) == ("zwave", {"homeAutomationDeviceUuid": double.uuid, "homeAutomationDeviceName": "double relay"})
        assert self.manager.get_event_text(event) == "protocol device linked: double relay"

        assert self.manager.set_protocol_device(double.uuid, ZwaveDevice()) == self.manager.set_protocol_device(double.uuid, None) == True
        assert double.homeAutomationDeviceProtocolDevice is None
        assert self.get_events_names() == ["HomeAutomationDeviceRegistered", "ProtocolDeviceLinked", "ProtocolDeviceUnlinked", "ProtocolDeviceLinked", "ProtocolDeviceUnlinked"]

        part = double.multiDeviceParts[0]
        for deviceUuid, protocolDevice, failure in [(part.uuid, ZwaveDevice(), "part of a device"), (self.relay.uuid, ZwaveDevice(), "TypeError"), (self.relay.uuid, "bad", "TypeError")]:
            assert self.manager.set_protocol_device(deviceUuid, protocolDevice) == False
            assert self.receivedEvents[-1].subEvent == failure
        with mock.patch.object(self.manager, "save_record", return_value=False):
            assert self.manager.set_protocol_device(double.uuid, ZwaveDevice()) == self.manager.set_protocol_device(double.uuid, None) == False
        assert double.homeAutomationDeviceProtocolDevice is None
        assert self.get_events_names() == ["FailedLinkProtocolDevice"] * 4 + ["FailedUnlinkProtocolDevice"]
        assert self.manager.set_protocol_device("unknown", None) == False

    def test_update_protocol_device(self):
        zwaveDevice = ZwaveDevice(readOnly=False)
        assert self.manager.update_protocol_device(self.relay.uuid, {}) == self.manager.update_protocol_device("unknown", {}) == False
        assert self.get_events_names() == ["ProtocolDeviceNotFound", "HomeAutomationDeviceNotFound"]

        device = Relay(homeAutomationDeviceName="hall", homeAutomationDeviceProtocolDevice=zwaveDevice, readOnly=False)
        assert self.manager.add_device(device) == True
        self.get_events_names()
        # one event for each information which really changes, never for a free content
        assert self.manager.update_protocol_device(device.uuid, {"protocolDeviceIsListening": False, "protocolDeviceWakeUpInterval": 3600, "zwaveEndpointsCount": 0, "extraData": {"note": "secret"}}) == True
        assert [(event.protocolDeviceAttributeName, event.protocolDeviceOldValue, event.protocolDeviceNewValue) for event in self.receivedEvents] == [("protocolDeviceIsListening", "True", "False"), ("protocolDeviceWakeUpInterval", "0.0", "3600.0")]
        self.get_events_names()

        for updateData, failure in [({"protocolDeviceIsListening": True, "zwaveEndpointsCount": -1}, "TypeError"), ({}, "value not conform")]:
            assert self.manager.update_protocol_device(device.uuid, updateData) == False
            assert (self.receivedEvents[-1].subEvent, zwaveDevice.protocolDeviceIsListening) == (failure, False)
        with mock.patch.object(self.manager, "save_record", return_value=False):
            assert self.manager.update_protocol_device(device.uuid, {"protocolDeviceIsListening": True}) == False
        device.lock()
        assert self.manager.update_protocol_device(device.uuid, {"protocolDeviceIsListening": True}) == False
        assert (self.receivedEvents[-1].subEvent, zwaveDevice.protocolDeviceIsListening) == ("device locked", False)
        assert self.get_events_names() == ["FailedChangeProtocolDeviceInformation"] * 4

    def test_reachability(self):
        assert self.manager.set_device_reachable(self.lamp.uuid) == True
        assert self.get_events_names() == []
        assert self.manager.set_device_unreachable(self.lamp.uuid, "no answer") == self.manager.set_device_unreachable(self.lamp.uuid) == True
        assert [(type(event).__name__, event.subEvent, event.targetHomeAutomationDeviceIsReachable) for event in self.receivedEvents] == [("HomeAutomationDeviceUnreachable", "no answer", False)]
        assert self.manager.set_device_reachable(self.lamp.uuid) == True
        assert self.get_events_names() == ["HomeAutomationDeviceUnreachable", "HomeAutomationDeviceReachable"]
        self.lamp.readOnly = True
        assert self.manager.set_device_reachable(self.lamp.uuid) == self.manager.set_device_unreachable(self.lamp.uuid) == False

    def test_unknown_device_and_unknown_value(self):
        for method, values in [("remove_device", []), ("update_device", [{}]), ("save_device", []), ("add_device_value", [None]), ("remove_device_value", ["open"]), ("request_value", ["open", True]), ("cancel_request", ["open"]), ("confirm_value", ["open", True]), ("set_device_reachable", []), ("set_device_unreachable", [])]:
            assert getattr(self.manager, method)("unknown", *values) == False
            assert self.get_events_names() == ["HomeAutomationDeviceNotFound"], method

        for key, eventKey in [("unknown", "unknown"), ("bad\nkey", ""), (None, "")]:
            assert self.manager.request_value(self.lamp.uuid, key, 1) == False
            assert self.receivedEvents[-1].homeAutomationDeviceValueKey == eventKey
        assert self.get_events_names() == ["HomeAutomationDeviceValueNotFound"] * 3

    def test_locked_manager(self):
        self.manager.readOnly = True
        assert self.manager.add_device(HomeAutomationDevice(readOnly=False)) == False
        assert self.manager.remove_device(self.lamp.uuid) == self.manager.request_value(self.lamp.uuid, "brightness", 50) == False
        assert self.manager.load_devices() == False
        assert (self.manager.devicesCount, self.receivedEvents) == (2, [])

    def test_forgotten_order_of_a_cover(self):
        cover = CoverController(homeAutomationDeviceName="shutter", readOnly=False)
        assert self.manager.add_device(cover) == self.manager.set_device_reachable(cover.uuid) == True
        assert self.manager.request_value(cover.uuid, "position", 100) == True
        self.get_events_names()

        # the protocol learns that the position is not wanted anymore
        assert self.manager.request_value(cover.uuid, "movement", "stopped") == True
        assert [event.targetHomeAutomationDeviceValueKey for event in self.receivedEvents] == ["position", "movement"]
        assert self.get_events_names() == ["HomeAutomationDeviceValueRequestCancelled", "HomeAutomationDeviceValueRequested"]

        # two values which do not depend on each other
        assert self.manager.request_value(self.lamp.uuid, "brightness", 50) == self.manager.request_value(cover.uuid, "movement", "opening") == True
        assert self.get_events_names() == ["HomeAutomationDeviceValueRequested"] * 2

    def test_role_which_follows_the_type(self):
        cover = CoverController(homeAutomationDeviceName="garage", readOnly=False)
        assert self.manager.add_device(cover) == True
        self.receivedEvents.clear()
        assert self.manager.update_device(cover.uuid, {"coverType": "garageDoor"}) == True
        assert [event.extraData for event in self.receivedEvents if type(event).__name__ == "HomeAutomationDeviceUpdated"] == [{"oldValues": {"coverType": "", "homeAutomationDeviceRole": "shutter"}, "newValues": {"coverType": "garageDoor", "homeAutomationDeviceRole": "gateOpening"}}]

    def test_place_wanted_temperature(self):
        manager = self.manager
        assert (manager.get_place_wanted_temperature("kitchen"), manager.set_place_wanted_temperature("kitchen", 20)) == (None, False)

        thermostats = [ThermostatController(homeAutomationDeviceName=name, homeAutomationDevicePlaceId="kitchen", readOnly=False) for name in ("first", "second", "disabled")]
        for thermostat in thermostats:
            assert manager.add_device(thermostat) == manager.set_device_reachable(thermostat.uuid) == True
        thermostats[1].get_value("wantedTemperature").set_limits(41, 86)
        thermostats[1].get_value("wantedTemperature").homeAutomationDeviceNumberValueUnit = "°F"
        thermostats[2].isActive = False

        assert manager.set_place_wanted_temperature("kitchen", 20) == True
        assert [thermostat.get_value("wantedTemperature").homeAutomationDeviceValueRequested for thermostat in thermostats] == [20, 68, None]
        manager.confirm_value(thermostats[0].uuid, "wantedTemperature", 20)
        manager.confirm_value(thermostats[1].uuid, "wantedTemperature", 68)
        assert manager.get_place_wanted_temperature("kitchen") == 20

        for temperature in (99, "20", None, True):
            assert manager.set_place_wanted_temperature("kitchen", temperature) == False

        # one thermostat does not have the value: the other one receives the order
        thermostats[1].remove_value("wantedTemperature")
        assert manager.set_place_wanted_temperature("kitchen", 18) == False
        assert thermostats[0].get_value("wantedTemperature").homeAutomationDeviceValueRequested == 18

    def test_event_classes_of_the_mother(self):
        # a state of a device never replaces an event of the manager, like its own opening
        eventClasses = self.manager.get_event_classes()
        for operation, eventClass in HomeAutomationManager.get_event_classes(self.manager).items():
            assert eventClasses[operation] is eventClass, operation

    def test_get_event_classes(self):
        eventClasses = self.manager.get_event_classes()

        # the operations of the mother are kept
        assert set(HomeAutomationManager.get_event_classes(self.manager)) <= set(eventClasses)
        assert all(issubclass(eventClass, Event) for eventClass in eventClasses.values())

    def test_get_event_text(self):
        self.manager.request_value(self.lamp.uuid, "brightness", 50)
        self.manager.request_value(self.lamp.uuid, "unknown", 50)
        self.manager.set_device_unreachable(self.lamp.uuid, "no answer")
        self.manager.remove_device("unknown")
        assert [self.manager.get_event_text(event) for event in self.receivedEvents] == [
            "home automation device value requested: lamp, brightness",
            "home automation device value not found: lamp, unknown",
            "home automation device unreachable: lamp (no answer)",
            "home automation device not found"
        ]

    def test_str(self):
        assert "devicesCount: 2" in str(self.manager)
        self.manager._logFilePath = 1
        assert str(self.manager) == NOT_CONFORM_TEXT

    def test_get_control_right(self):
        assert self.manager.get_control_right(self.lamp.uuid) == "controlLights"
        assert self.manager.get_control_right(self.relay.uuid) == "openDoors"
        assert self.manager.get_control_right("unknown") == ""
