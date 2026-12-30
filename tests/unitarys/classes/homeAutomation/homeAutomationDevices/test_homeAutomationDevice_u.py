"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_DOOR_OPENING
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import *
from tests.commons.commonClassTests_u import *

class Test_homeAutomationDevice_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDevice

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                static methods
                properties
                readOnly property
                check methods
                state methods
                reachability methods
                reachability methods of a locked class
                device never seen
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = HomeAutomationDevice

    def setUp(self):
        self.lastSeenDatetime = datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc)
        self.values = {
            "homeAutomationDeviceName": "relay of the entrance",
            "homeAutomationDeviceRole": HOME_AUTOMATION_ROLE_DOOR_OPENING,
            "homeAutomationDeviceDomicileId": "uuid of the domicile",
            "homeAutomationDevicePlaceId": "uuid of the entrance",
            "homeAutomationDeviceProtocolName": "gpio",
            "homeAutomationDeviceAddress": "17",
            "homeAutomationDeviceEngineName": "engine",
            "homeAutomationDeviceManufacturer": "testManufacturer",
            "homeAutomationDeviceModel": "testModel",
            "homeAutomationDeviceIsReachable": True,
            "homeAutomationDeviceLastSeenDatetime": self.lastSeenDatetime
        }
        self.textsNames = [name for name in self.values if type(self.values[name]) is str]
        self.instance = HomeAutomationDevice(**self.values, id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "HomeAutomationDevice"
        assert self.instance.className == "HomeAutomationDevice"
        assert self.instance.isConform == True

    def test_creation(self):
        for name in self.values:
            assert getattr(self.instance, name) == self.values[name], name
        assert self.instance.homeAutomationDeviceLastSeenDatetimeIsoFormat == "2026-01-01T08:00:00+00:00"

        device = HomeAutomationDevice()
        assert device.readOnly == True
        for name in self.textsNames:
            assert getattr(device, name) == "", name
        assert (device.homeAutomationDeviceIsReachable, device.homeAutomationDeviceLastSeenDatetime) == (False, None)
        assert device.homeAutomationDeviceLastSeenDatetimeIsoFormat == ""

    def test_creation_with_bad_values(self):
        badValues = [{name: "a\nb"} for name in self.textsNames] + [{name: 1} for name in self.values] + [{"id": "bad"}]

        for values in badValues:
            with self.assertRaises(TypeError):
                HomeAutomationDevice(**values)

    def test_static_methods(self):
        for check, maxLength in ((HomeAutomationDevice.check_name_conformity, 100), (HomeAutomationDevice.check_address_conformity, 200)):
            for text in ("lampe du salon", "cuisine-été", "192.0.2.1", "a" * maxLength):
                assert check(text) == True, text
            for text in ("", " a", "a ", "a\n", "a" * (maxLength + 1), 1, None):
                assert check(text) == False, text

        localDatetime = datetime(2026, 12, 26, 14, 30)
        assert HomeAutomationDevice.convert_device_datetime(None) is None
        assert HomeAutomationDevice.convert_device_datetime(localDatetime) == localDatetime.astimezone(timezone.utc)
        assert HomeAutomationDevice.convert_device_datetime(localDatetime).tzinfo is timezone.utc

        with self.assertRaises(ValueError):
            HomeAutomationDevice.convert_device_datetime(datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=2))))

    def test_properties(self):
        values = {name: "newValue" for name in self.textsNames} | {"homeAutomationDeviceIsReachable": False, "homeAutomationDeviceLastSeenDatetime": self.lastSeenDatetime + timedelta(hours=1)}
        assert values.keys() == self.values.keys()

        for name, value in values.items():
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

            with self.assertRaises(TypeError):
                setattr(self.instance, name, 1)
            assert getattr(self.instance, name) == value

        assert self.instance.instanceVersion == len(values) + 1

        for name in self.textsNames:
            setattr(self.instance, name, "")
            assert getattr(self.instance, name) == ""
        self.instance.homeAutomationDeviceLastSeenDatetime = None
        assert self.instance.homeAutomationDeviceLastSeenDatetime is None

        self.instance.lock()

        for name, value in values.items():
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_readOnly_property(self):
        with self.assertRaises(PermissionError):
            self.instance.homeAutomationDeviceLastSeenDatetimeIsoFormat = ""

    def test_check_methods(self):
        for name in self.values:
            device = HomeAutomationDevice()
            assert getattr(device, f"check_{name}_conformity")() == True
            setattr(device, f"_{name}", 1)
            assert getattr(device, f"check_{name}_conformity")() == False
            assert device.check_attributes_conformity() == False

        device = HomeAutomationDevice()
        device._id = "bad"
        assert device.check_attributes_conformity() == False

    def test_state_methods(self):
        assert self.instance.is_usable() == True
        self.instance.set_unreachable()
        assert self.instance.is_usable() == False
        self.instance.set_reachable()
        self.instance.disable()
        assert self.instance.is_usable() == False

        assert self.instance.has_role(HOME_AUTOMATION_ROLE_DOOR_OPENING) == True
        for role in (HOME_AUTOMATION_ROLE_LIGHTING, "", None, 1):
            assert self.instance.has_role(role) == False, role
        # unknown role
        assert HomeAutomationDevice().has_role("") == False

    def test_reachability_methods(self):
        start = datetime.now(timezone.utc)
        assert self.instance.set_unreachable() == True
        assert (self.instance.homeAutomationDeviceIsReachable, self.instance.homeAutomationDeviceLastSeenDatetime) == (False, self.lastSeenDatetime)

        assert self.instance.set_reachable() == True
        assert self.instance.homeAutomationDeviceIsReachable == True
        assert start <= self.instance.homeAutomationDeviceLastSeenDatetime <= datetime.now(timezone.utc)

    def test_reachability_methods_of_a_locked_class(self):
        self.instance.lock()
        data = self.instance.to_dict()

        assert self.instance.set_reachable() == False
        assert self.instance.set_unreachable() == False
        assert self.instance.to_dict() == data

    def test_device_never_seen(self):
        device = HomeAutomationDevice(homeAutomationDeviceName="lamp")
        rebuilt = HomeAutomationDevice.__init_from_json__(device.to_json())
        assert rebuilt == device
        assert rebuilt.homeAutomationDeviceLastSeenDatetime is None

        with self.assertRaises(TypeError):
            HomeAutomationDevice.__init_from_dict__(device.to_dict() | {"homeAutomationDeviceLastSeenDatetimeIsoFormat": None})
        with self.assertRaises(ValueError):
            HomeAutomationDevice.__init_from_dict__(device.to_dict() | {"homeAutomationDeviceLastSeenDatetimeIsoFormat": "bad"})

    def test_update(self):
        values = {name: "newValue" for name in self.textsNames} | {"homeAutomationDeviceIsReachable": False, "homeAutomationDeviceLastSeenDatetime": None, "description": "updated"}
        assert self.instance.update(values | {"unknown": 1}) == True
        for name in values:
            assert getattr(self.instance, name) == values[name], name

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"homeAutomationDeviceRole": 1})

        self.instance.lock()
        assert self.instance.update({"homeAutomationDeviceName": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        for name in self.textsNames + ["homeAutomationDeviceIsReachable"]:
            assert data[name] == self.values[name], name
        assert data["homeAutomationDeviceLastSeenDatetimeIsoFormat"] == "2026-01-01T08:00:00+00:00"

        device = HomeAutomationDevice(readOnly=False)
        assert device.from_dict(data) == True
        for name in self.values:
            assert getattr(device, name) == self.values[name], name

        for badData in (data | {"homeAutomationDeviceName": "refused", "homeAutomationDeviceLastSeenDatetimeIsoFormat": "bad"}, {"homeAutomationDeviceName": "refused"}, "bad"):
            assert device.from_dict(badData) == False
            assert device.homeAutomationDeviceName == "relay of the entrance"

        self.instance.lock()
        assert self.instance.from_dict(data) == False
        device._homeAutomationDeviceName = 1
        assert device.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        for name in self.textsNames + ["homeAutomationDeviceIsReachable"]:
            assert (f"{name}: {self.values[name]}" in text) == (name != "homeAutomationDeviceAddress"), name
        assert "homeAutomationDeviceLastSeenDatetimeIsoFormat: 2026-01-01T08:00:00+00:00" in text

        self.instance._homeAutomationDeviceName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
