"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.relay import Relay
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightBulb import LightBulb
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightController import LightController
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import Sensor
from classes.homeAutomation.protocolDevices.zwaveDevice import ZwaveDevice
from tests.commons.commonDeviceTests_u import *

class Test_multiDevice_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the MultiDevice

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                parts follow the device
                parts methods
                parts refused
                locked device
                parts built again
                part of a disabled mod
                part which can not be written
                hidden attributes
    """

    coreClass = MultiDevice

    def create_double_relay(self):
        self.kitchen = Relay(homeAutomationDeviceName="kitchen", homeAutomationDeviceAddress="1", homeAutomationDevicePlaceId="kitchen", readOnly=False)
        self.hall = Relay(homeAutomationDeviceName="hall", homeAutomationDeviceAddress="2", readOnly=False)

        return MultiDevice(multiDeviceParts=[self.kitchen, self.hall], homeAutomationDeviceName="double relay", homeAutomationDevicePlaceId="cupboard", homeAutomationDeviceProtocolName="zwave", homeAutomationDeviceAddress="12", homeAutomationDeviceEngineName="engine", homeAutomationDeviceDomicileId="house", readOnly=False)

    def test_parts_follow_the_device(self):
        device = self.create_double_relay()
        for part in [self.kitchen, self.hall]:
            assert (part.homeAutomationDeviceProtocolName, part.homeAutomationDeviceEngineName, part.homeAutomationDeviceDomicileId) == ("zwave", "engine", "house")
        # each part keeps its own place and its own address, the one without place takes the place of the device
        assert (self.kitchen.homeAutomationDevicePlaceId, self.hall.homeAutomationDevicePlaceId) == ("kitchen", "cupboard")
        assert (self.kitchen.homeAutomationDeviceAddress, self.hall.homeAutomationDeviceAddress) == ("1", "2")

        assert device.set_reachable() == True
        assert self.kitchen.is_usable() == self.hall.is_usable() == True
        assert self.hall.homeAutomationDeviceLastSeenDatetime == device.homeAutomationDeviceLastSeenDatetime
        assert device.set_unreachable() == True
        assert self.kitchen.is_usable() == self.hall.is_usable() == False

        # the device changes of place: the part which was with it follows
        assert device.update({"homeAutomationDevicePlaceId": "garage", "homeAutomationDeviceEngineName": "otherEngine"}) == True
        assert (self.kitchen.homeAutomationDevicePlaceId, self.hall.homeAutomationDevicePlaceId) == ("kitchen", "garage")
        assert self.hall.homeAutomationDeviceEngineName == "otherEngine"

    def test_parts_methods(self):
        device = self.create_double_relay()
        bulb = LightBulb(homeAutomationDeviceName="bulb")
        assert (device.have_part(self.hall.uuid), device.get_part(self.hall.uuid) is self.hall) == (True, True)
        assert (device.have_part("unknown"), device.get_part(None)) == (False, None)
        assert device.add_part(bulb) == True
        assert device.get_parts_by_class(Relay) == [self.kitchen, self.hall]
        assert device.get_parts_by_class(LightController) == [bulb]
        assert device.get_parts_by_class(Sensor) == []
        assert device.remove_part(bulb.uuid) == True
        assert device.remove_part(bulb.uuid) == False
        assert device.multiDeviceParts == [self.kitchen, self.hall]

        device.multiDeviceParts.clear()
        assert len(device.multiDeviceParts) == 2
        assert device.update({"multiDeviceParts": [self.hall]}) == True
        assert device.multiDeviceParts == [self.hall]

    def test_parts_refused(self):
        device = self.create_double_relay()
        broken = Relay()
        broken._id = "bad"

        for part in [self.hall, MultiDevice(), MainClass(), None, broken, Relay(homeAutomationDeviceProtocolDevice=ZwaveDevice())]:
            assert device.add_part(part) == False
            with self.assertRaises(TypeError):
                device.multiDeviceParts = [self.hall, part]
            with self.assertRaises(TypeError):
                MultiDevice(multiDeviceParts=[self.hall, part])
        with self.assertRaises(TypeError):
            MultiDevice(multiDeviceParts="bad")
        assert len(device.multiDeviceParts) == 2

        self.hall._id = "bad"
        assert device.check_multiDeviceParts_conformity() == device.check_attributes_conformity() == False
        assert device.to_dict() == {}

    def test_locked_device(self):
        device = self.create_double_relay()
        device.lock()
        assert device.add_part(Relay()) == device.remove_part(self.hall.uuid) == device.set_reachable() == device.set_unreachable() == False
        with self.assertRaises(PermissionError):
            device.multiDeviceParts = []
        # only a locked copy is given: an order to a copy would never be sent
        assert device.get_part(self.hall.uuid).turn_on() == False
        assert self.hall.has_waiting_order() == False

    def test_parts_built_again(self):
        device = self.create_double_relay()
        device.set_reachable()
        self.hall.turn_on()
        rebuilt = MultiDevice.__init_from_dict__(device.to_dict())
        assert rebuilt == device
        assert rebuilt.checksum == device.checksum
        hall = rebuilt.get_part(self.hall.uuid)
        assert (type(hall), hall.has_waiting_order(), hall.homeAutomationDeviceIsReachable) == (Relay, True, True)

        data = device.to_dict()
        for badParts in ["bad", [{}], [None], data["multiDeviceParts"] + data["multiDeviceParts"]]:
            assert device.from_dict({**data, "multiDeviceParts": badParts}) == False
            assert device.to_dict() == data
            with self.assertRaises((TypeError, KeyError)):
                MultiDevice.__init_from_dict__({**data, "multiDeviceParts": badParts})

    def test_part_of_a_disabled_mod(self):
        data = MultiDevice(multiDeviceParts=[self.create_double_relay().get_part(self.hall.uuid)]).to_dict()
        record = data["multiDeviceParts"][0]
        record["deviceClassesNames"] = ["GardenGate", *record["deviceClassesNames"]]
        record["deviceData"]["gateWidth"] = 3

        device = MultiDevice.__init_from_dict__(data)
        assert type(device.get_part(self.hall.uuid)) is Relay
        # nothing of the mod is lost
        savedRecord = device.to_dict()["multiDeviceParts"][0]
        assert (savedRecord["deviceClassesNames"][0], savedRecord["deviceData"]["gateWidth"]) == ("GardenGate", 3)

    def test_part_which_can_not_be_written(self):
        device = self.create_double_relay()
        with mock.patch.object(self.hall, "to_dict", side_effect=RuntimeError()):
            assert device.to_dict() == {}

    def test_hidden_attributes(self):
        assert "multiDeviceParts" in MultiDevice.get_hidden_attributes_names()
        device = self.create_double_relay()
        assert "multiDeviceParts: ['kitchen', 'hall']" in str(device)
