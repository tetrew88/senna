"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testDevices import *

class ToolTestPump(HomeAutomationDevice):
    """
        example of device written by a mod
    """
    pass

class ToolTestBrokenPump(HomeAutomationDevice):
    """
        device of a mod which can not be loaded
    """
    @classmethod
    def __init_from_dict__(cls, data: dict):
        raise RuntimeError("error of the mod")

class Test_homeAutomationDeviceTool_u(DevicesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTool

            heritage:
                DevicesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                check_filters_conformity
                have_same_address
                get_device_class
                get_device_classes_names
                record of a device
                record not conform
                device of a disabled mod
                device of a mod which fails
                damaged record
                find_devices
                sort_devices
                is_device_in_target
    """

    coreClass = HomeAutomationDeviceTool

    def setUp(self):
        DevicesTests.setUp(self)
        self.instance = HomeAutomationDeviceTool(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("homeAutomationDeviceTool", "HomeAutomationDeviceTool", True)

        with self.assertRaises(TypeError):
            HomeAutomationDeviceTool(toolName=1)

    def test_check_filters_conformity(self):
        for filters, answer in [({}, True), ({"homeAutomationDeviceRole": "lighting"}, True), ({1: "lighting"}, False), (None, False), ([], False)]:
            assert HomeAutomationDeviceTool.check_filters_conformity(filters) == answer, filters

    def test_have_same_address(self):
        lamp, otherLamp = self.create_lamp(), self.create_lamp()
        assert HomeAutomationDeviceTool.have_same_address(lamp, otherLamp) == True

        for name in ["homeAutomationDeviceAddress", "homeAutomationDeviceProtocolName", "homeAutomationDeviceEngineName"]:
            otherLamp = self.create_lamp()
            setattr(otherLamp, name, "other")
            assert HomeAutomationDeviceTool.have_same_address(lamp, otherLamp) == False, name

        # an unknown address is not an address
        assert HomeAutomationDeviceTool.have_same_address(HomeAutomationDevice(), HomeAutomationDevice()) == False
        assert HomeAutomationDeviceTool.have_same_address(lamp, None) == HomeAutomationDeviceTool.have_same_address(None, lamp) == False

    def test_get_device_class(self):
        assert HomeAutomationDeviceTool.get_device_class("HomeAutomationDevice") is HomeAutomationDevice
        assert HomeAutomationDeviceTool.get_device_class("ToolTestPump") is ToolTestPump

        for name in ["Monitor", "", None]:
            assert HomeAutomationDeviceTool.get_device_class(name) is None

    def test_get_device_classes_names(self):
        assert HomeAutomationDeviceTool.get_device_classes_names(ToolTestPump()) == ["ToolTestPump", "HomeAutomationDevice"]
        assert HomeAutomationDeviceTool.get_device_classes_names(None) == []

    def test_record(self):
        lamp = self.create_lamp()
        lamp.set_reachable()
        lamp.confirm_value("brightness", 20)
        lamp.request_value("brightness", 50)
        record = HomeAutomationDeviceTool.get_device_record(lamp)
        assert (record["uuid"], record["deviceClassesNames"]) == (lamp.uuid, ["HomeAutomationDevice"])

        device = HomeAutomationDeviceTool.build_device(record)
        assert (device.uuid, device.homeAutomationDeviceAddress, device.homeAutomationDeviceLastSeenDatetime) == (lamp.uuid, LAMP_ADDRESS, lamp.homeAutomationDeviceLastSeenDatetime)
        assert device.get_value("brightness").homeAutomationDeviceValueConfirmed == 20

        # the content asked is forgotten, and the device did not answer yet
        assert device.get_waiting_values() == []
        assert device.homeAutomationDeviceIsReachable == False

        # the device and the record do not change
        assert len(lamp.get_waiting_values()) == 1
        assert record["deviceData"]["homeAutomationDeviceIsReachable"] == True

        pump = HomeAutomationDeviceTool.build_device(HomeAutomationDeviceTool.get_device_record(ToolTestPump()))
        assert type(pump) is ToolTestPump

    def test_record_not_conform(self):
        lamp = self.create_lamp()
        assert HomeAutomationDeviceTool.get_device_record(None) == {}
        assert HomeAutomationDeviceTool.get_device_record(lamp, {"uuid": lamp.uuid}) == {}
        lamp._homeAutomationDeviceName = 1
        assert HomeAutomationDeviceTool.get_device_record(lamp) == {}

    def test_disabled_mod(self):
        record = HomeAutomationDeviceTool.get_device_record(self.create_lamp())
        record["deviceClassesNames"] = ["PoolPump", "HomeAutomationDevice"]
        record["deviceData"]["poolPumpFlow"] = 12

        device = HomeAutomationDeviceTool.build_device(record)
        assert type(device) is HomeAutomationDevice
        device.homeAutomationDeviceName = "pump"

        # the mod finds its informations when it comes back
        newRecord = HomeAutomationDeviceTool.get_device_record(device, record)
        assert newRecord["deviceClassesNames"] == ["PoolPump", "HomeAutomationDevice"]
        assert (newRecord["deviceData"]["poolPumpFlow"], newRecord["deviceData"]["homeAutomationDeviceName"]) == (12, "pump")

        # same class as in the record: nothing of the old record is kept
        record["deviceClassesNames"] = ["HomeAutomationDevice"]
        assert "poolPumpFlow" not in HomeAutomationDeviceTool.get_device_record(device, record)["deviceData"]

    def test_mod_which_fails(self):
        device = ToolTestBrokenPump(homeAutomationDeviceName="pump")
        loadedDevice = HomeAutomationDeviceTool.build_device(HomeAutomationDeviceTool.get_device_record(device))
        assert (type(loadedDevice), loadedDevice.uuid, loadedDevice.homeAutomationDeviceName) == (HomeAutomationDevice, device.uuid, "pump")

    def test_damaged_record(self):
        record = HomeAutomationDeviceTool.get_device_record(self.create_lamp())

        for badRecord in [None, {}, {**record, "uuid": "other"}, {**record, "deviceClassesNames": ["Unknown"]}, {**record, "deviceClassesNames": None}, {**record, "deviceData": {}}, {**record, "deviceData": None}]:
            assert HomeAutomationDeviceTool.build_device(badRecord) is None

    def test_parts(self):
        relay = Relay(readOnly=False)
        device = MultiDevice(multiDeviceParts=[relay])
        assert HomeAutomationDeviceTool.get_device_parts(relay) == HomeAutomationDeviceTool.get_device_parts(None) == []
        assert HomeAutomationDeviceTool.get_device_parts(MultiDevice(multiDeviceParts=[relay], readOnly=False)) == [relay]

        # an old order must not open a door after a restart, even for a part
        relay.turn_on()
        assert HomeAutomationDeviceTool.build_device(HomeAutomationDeviceTool.get_device_record(device)).get_part(relay.uuid).has_waiting_order() == False
        assert HomeAutomationDeviceTool.build_device(HomeAutomationDeviceTool.get_device_record(device, keepRequests=True)).get_part(relay.uuid).has_waiting_order() == True

    def test_find_devices(self):
        lamp, relay = self.create_lamp(), self.create_relay()
        devices = [lamp, relay, None]
        assert HomeAutomationDeviceTool.find_devices(devices, {"homeAutomationDeviceRole": "lighting"}) == [lamp]
        assert HomeAutomationDeviceTool.find_devices(devices, {"homeAutomationDevicePlaceId": "entrance", "homeAutomationDeviceIsReachable": False}) == [relay]
        assert HomeAutomationDeviceTool.find_devices(devices, {"homeAutomationDevicePlaceId": "entrance", "homeAutomationDeviceIsReachable": True}) == []
        assert HomeAutomationDeviceTool.find_devices(devices, {"unknownAttribute": 1}) == []
        assert HomeAutomationDeviceTool.find_devices(devices, None) == HomeAutomationDeviceTool.find_devices(None, {}) == []

    def test_sort_devices(self):
        names = ["lamp", "Door", "Lamp", "alarm"]
        devices = [HomeAutomationDevice(homeAutomationDeviceName=name) for name in names]
        sortedDevices = HomeAutomationDeviceTool.sort_devices([*devices, None])
        assert [device.homeAutomationDeviceName.casefold() for device in sortedDevices] == ["alarm", "door", "lamp", "lamp"]
        assert HomeAutomationDeviceTool.sort_devices(devices[::-1]) == sortedDevices
        assert HomeAutomationDeviceTool.sort_devices(None) == []

    def test_is_device_in_target(self):
        lamp = self.create_lamp()
        for target, answer in [(("device", lamp.uuid), True), (("device", lamp.uuid, "alarm"), True), (("device", ""), False), (("place", "kitchen"), True), (("place", "kitchen", "alarm"), False),
                               (("place", ""), False), (("domicile", ""), True), (("domicile", "", "lighting"), True), (("domicile", "other"), False), (("house", ""), False)]:
            assert HomeAutomationDeviceTool.is_device_in_target(lamp, *target) == answer, target

        assert HomeAutomationDeviceTool.is_device_in_target(None, "domicile", "") == False