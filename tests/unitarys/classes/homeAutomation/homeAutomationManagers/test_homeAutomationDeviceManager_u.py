"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from globalValues import BUTTON_SHORT_PRESS
from classes.homeAutomation.homeAutomationDevices.actuators.lightControllers.lightBulb import LightBulb
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.remoteController import RemoteController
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
                get_event_classes
                get_event_text
                __str__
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
