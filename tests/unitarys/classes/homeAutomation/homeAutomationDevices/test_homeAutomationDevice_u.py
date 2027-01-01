"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from globalValues import COVER_GARAGE_DOOR
from globalValues import COVER_GATE
from classes.homeAutomation.homeAutomationDevices.controllableDevices.coverControllers.coverController import CoverController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightBulb import LightBulb
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lockControllers.lockController import LockController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.sirenControllers.sirenController import SirenController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.thermostatControllers.thermostatController import ThermostatController
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from globalValues import HOME_AUTOMATION_ROLE_DOOR_OPENING
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.domiciles.places.rooms.room import Room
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
                values of the class
                ProtocolDevice
                ProtocolDevice built again
                ProtocolDevice of a mod
                properties
                readOnly property
                check methods
                state methods
                reachability methods
                reachability methods of a locked class
                device never seen
                properties of the values
                values conformity
                add, get and remove methods of the values
                lists of values
                contents of the values and hidden attributes
                request methods
                values of a locked class
                values and update
                values built again
                choice, color and text built again
                value whose class is unknown
                falsified values
                update
                to_dict and from_dict
                refusal of the mother
                __str__
                attributes that the user can change
                right needed by each kind of device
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

        for number in (0, 1, 2.5):
            assert HomeAutomationDevice.check_positive_number_conformity(number) == True, number
        for number in (-1, True, "1", None, float("nan"), float("inf")):
            assert HomeAutomationDevice.check_positive_number_conformity(number) == False, number

    def test_values_of_the_class(self):
        # nothing by default: the daughters give their values and their events
        assert (HomeAutomationDevice.create_basic_values(), self.instance.get_state_events("on", None, True), self.instance.is_momentary_value("on")) == ([], [], False)

        first = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="first")
        other = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="other")
        values = [first]
        assert HomeAutomationDevice.add_missing_values(values, [HomeAutomationDeviceValue(homeAutomationDeviceValueKey="first"), other]) == [first, other]
        assert values == [first]
        assert HomeAutomationDevice.add_missing_values("bad", [other]) == "bad"

    def test_protocol_device(self):
        zwaveDevice = ZwaveDevice(readOnly=False)
        device = HomeAutomationDevice(homeAutomationDeviceAddress="12", readOnly=False)
        device.homeAutomationDeviceProtocolDevice = zwaveDevice
        # the device takes the protocol of its ProtocolDevice
        assert (device.homeAutomationDeviceProtocolName, device.homeAutomationDeviceProtocolDevice is zwaveDevice) == ("zwave", True)
        assert "homeAutomationDeviceProtocolDevice: ZwaveDevice" in str(device)

        # another protocol, an address refused by the protocol, a bad type
        for values in [{"homeAutomationDeviceProtocolName": "gpio"}, {"homeAutomationDeviceAddress": "192.0.2.1"}]:
            with self.assertRaises(TypeError):
                HomeAutomationDevice(**values, homeAutomationDeviceProtocolDevice=zwaveDevice)
        with self.assertRaises(TypeError):
            device.homeAutomationDeviceProtocolDevice = "bad"
        device.homeAutomationDeviceAddress = "5000"
        assert device.check_homeAutomationDeviceProtocolDevice_conformity() == device.check_attributes_conformity() == False

        # the device changes of protocol
        assert device.update({"homeAutomationDeviceProtocolDevice": ProtocolDevice(protocolDeviceProtocolName="wifi"), "homeAutomationDeviceProtocolName": "wifi"}) == True
        assert device.isConform == True
        assert device.update({"homeAutomationDeviceProtocolDevice": None}) == True

        device.lock()
        with self.assertRaises(PermissionError):
            device.homeAutomationDeviceProtocolDevice = None

    def test_protocol_device_built_again(self):
        data = HomeAutomationDevice(homeAutomationDeviceProtocolDevice=ZwaveDevice(zwaveEndpointsCount=2)).to_dict()
        record = data["homeAutomationDeviceProtocolDevice"]
        assert record["protocolDeviceClassesNames"] == ["ZwaveDevice", "ProtocolDevice"]

        # a bad data is never hidden by the mother of the class
        for badRecord in ["bad", {}, {**record, "protocolDeviceClassesNames": "ZwaveDevice"}, {**record, "protocolDeviceClassesNames": ["unknown"]}, {**record, "protocolDeviceData": {**record["protocolDeviceData"], "zwaveEndpointsCount": -1}}]:
            with self.assertRaises((TypeError, KeyError, ValueError)):
                HomeAutomationDevice.__init_from_dict__({**data, "homeAutomationDeviceProtocolDevice": badRecord})
        with self.assertRaises(TypeError):
            HomeAutomationDevice.__init_from_dict__({**data, "homeAutomationDeviceProtocolName": "gpio"})

    def test_protocol_device_of_a_mod(self):
        class BrokenProtocolDevice(ProtocolDevice):
            def __init__(self, **values):
                raise RuntimeError()

        data = HomeAutomationDevice(homeAutomationDeviceProtocolDevice=ProtocolDevice(protocolDeviceProtocolName="radio")).to_dict()
        record = data["homeAutomationDeviceProtocolDevice"]
        record["protocolDeviceData"]["radioChannel"] = 4

        # mod disabled, then mod which fails: the mother is used and nothing of the mod is lost
        for className in ["RadioDevice", "BrokenProtocolDevice"]:
            record["protocolDeviceClassesNames"] = [className, "ProtocolDevice"]
            device = HomeAutomationDevice.__init_from_dict__(data)
            assert type(device.homeAutomationDeviceProtocolDevice) is ProtocolDevice
            savedRecord = device.to_dict()["homeAutomationDeviceProtocolDevice"]
            assert (savedRecord["protocolDeviceClassesNames"], savedRecord["protocolDeviceData"]["radioChannel"]) == ([className, "ProtocolDevice"], 4)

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

    def create_values(self):
        """
            method used for create the values of a lamp
        """
        return [
            HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="switch", homeAutomationDeviceValueConfirmed=False, homeAutomationDeviceValueIsWritable=True, readOnly=False),
            HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="brightness", homeAutomationDeviceNumberValueMinimum=0, homeAutomationDeviceNumberValueMaximum=99, homeAutomationDeviceValueIsWritable=True, readOnly=False),
            HomeAutomationDeviceValue(homeAutomationDeviceValueKey="firmware", homeAutomationDeviceValueConfirmed="1.2", readOnly=False)
        ]

    def test_properties_of_the_values(self):
        values = self.create_values()
        assert HomeAutomationDevice().homeAutomationDeviceValues == []
        assert HomeAutomationDevice(homeAutomationDeviceValues=values).homeAutomationDeviceValues == values

        version = self.instance.instanceVersion
        self.instance.homeAutomationDeviceValues = values
        assert self.instance.instanceVersion == version + 1

        # copies of the list, but the values are the ones of the device
        values.clear()
        self.instance.homeAutomationDeviceValues.clear()
        assert len(self.instance.homeAutomationDeviceValues) == 3
        self.instance.homeAutomationDeviceValues[1].request_value(50)
        assert self.instance.get_value("brightness").homeAutomationDeviceValueRequested == 50

        for badValues in (None, [1], [HomeAutomationDeviceValue()]):
            with self.assertRaises(TypeError):
                self.instance.homeAutomationDeviceValues = badValues
        for badValues in ("bad", [1]):
            with self.assertRaises(TypeError):
                HomeAutomationDevice(homeAutomationDeviceValues=badValues)

        self.instance.lock()
        with self.assertRaises(PermissionError):
            self.instance.homeAutomationDeviceValues = []

    def test_values_conformity(self):
        values = self.create_values()
        assert HomeAutomationDevice.check_values_conformity([]) == True
        assert HomeAutomationDevice.check_values_conformity(values) == True

        brokenValue = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="broken")
        brokenValue._homeAutomationDeviceValueName = 1
        for badValues in (None, (), values + values[:1], [brokenValue], [HomeAutomationDeviceValue()], [MainClass()]):
            assert HomeAutomationDevice.check_values_conformity(badValues) == False

        self.instance._homeAutomationDeviceValues = [brokenValue]
        assert self.instance.check_homeAutomationDeviceValues_conformity() == False
        assert self.instance.check_attributes_conformity() == False

    def test_add_get_and_remove_methods_of_the_values(self):
        values = self.create_values()

        for value in values:
            assert self.instance.add_value(value) == True
            assert self.instance.add_value(value) == False
        assert self.instance.homeAutomationDeviceValues == values
        assert self.instance.add_value("bad") == False

        assert self.instance.get_value("brightness") is values[1]
        assert self.instance.have_value("brightness") == True
        for key in ("unknown", "", None, []):
            assert self.instance.get_value(key) is None
            assert self.instance.have_value(key) == False
            assert self.instance.remove_value(key) == False

        assert self.instance.remove_value("brightness") == True
        assert self.instance.homeAutomationDeviceValues == [values[0], values[2]]

    def test_lists_of_values(self):
        values = self.create_values()
        self.instance.homeAutomationDeviceValues = values

        assert self.instance.get_writable_values() == values[:2]
        assert self.instance.get_waiting_values() == []
        values[0].request_on()
        assert self.instance.get_waiting_values() == [values[0]]

    def test_contents_of_the_values_and_hidden_attributes(self):
        assert HomeAutomationDevice.get_hidden_attributes_names() == ["homeAutomationDeviceAddress"]
        assert self.instance.get_values_contents() == {}

        self.instance.homeAutomationDeviceValues = self.create_values()[:2] + [HomeAutomationDeviceValue(homeAutomationDeviceValueKey="code", homeAutomationDeviceValueConfirmed="4821", homeAutomationDeviceValueIsSecret=True)]
        self.instance.request_value("brightness", 50)
        assert self.instance.get_values_contents() == {"switch": {"confirmed": False, "requested": None}, "brightness": {"confirmed": None, "requested": 50}, "code": {"confirmed": "hidden", "requested": "hidden"}}

    def test_request_methods(self):
        self.instance.homeAutomationDeviceValues = self.create_values()
        version = self.instance.instanceVersion

        assert self.instance.request_value("brightness", 50) == True
        assert self.instance.get_value("brightness").is_waiting() == True
        assert self.instance.confirm_value("brightness", 50) == True
        assert self.instance.get_value("brightness").is_waiting() == False
        self.instance.request_value("brightness", 60)
        assert self.instance.cancel_request("brightness") == True
        assert self.instance.instanceVersion == version + 4

        for key, content in (("brightness", 150), ("firmware", "2.0"), ("unknown", 1)):
            assert self.instance.request_value(key, content) == False
        for key, content in (("brightness", "bad"), ("unknown", 1)):
            assert self.instance.confirm_value(key, content) == False
        for key in ("brightness", "unknown"):
            assert self.instance.cancel_request(key) == False
        assert self.instance.instanceVersion == version + 4

    def test_values_of_a_locked_class(self):
        self.instance.homeAutomationDeviceValues = self.create_values()
        self.instance.request_value("switch", True)
        self.instance.lock()
        data = self.instance.to_dict()

        assert self.instance.request_value("brightness", 50) == False
        assert self.instance.confirm_value("switch", True) == False
        assert self.instance.cancel_request("switch") == False
        assert self.instance.add_value(HomeAutomationDeviceValue(homeAutomationDeviceValueKey="new")) == False
        assert self.instance.remove_value("switch") == False
        # copies are given
        assert self.instance.get_value("brightness").request_value(50) == True
        assert self.instance.get_writable_values()[0].confirm_value(True) == True
        assert self.instance.to_dict() == data

    def test_values_and_update(self):
        values = self.create_values()
        assert self.instance.update({"homeAutomationDeviceValues": values}) == True
        assert self.instance.homeAutomationDeviceValues == values
        with self.assertRaises(TypeError):
            self.instance.update({"homeAutomationDeviceValues": [1]})

    def test_values_built_again(self):
        self.instance.homeAutomationDeviceValues = self.create_values()
        self.instance.request_value("brightness", 50)
        data = self.instance.to_dict()
        assert [value["valueClassesNames"][0] for value in data["homeAutomationDeviceValues"]] == ["HomeAutomationDeviceBooleanValue", "HomeAutomationDeviceNumberValue", "HomeAutomationDeviceValue"]

        # init from dict, json and bytes: the same tests as a device without value
        self.test__init_from_dict__()
        self.test__init_from_json__()
        self.test__init_from_bytes__()

        device = HomeAutomationDevice(readOnly=False)
        assert device.from_dict(data) == True
        assert device.to_dict() == data
        assert [type(value) for value in device.homeAutomationDeviceValues] == [HomeAutomationDeviceBooleanValue, HomeAutomationDeviceNumberValue, HomeAutomationDeviceValue]
        assert device.get_value("brightness").homeAutomationDeviceValueRequested == 50

    def test_choice_color_and_text_built_again(self):
        values = [
            HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueKey="effect", homeAutomationDeviceValueChoices=[{"value": 1, "name": "rainbow"}], readOnly=False),
            HomeAutomationDeviceColorValue(homeAutomationDeviceValueKey="color", homeAutomationDeviceValueConfirmed="#ff8800", readOnly=False),
            HomeAutomationDeviceTextValue(homeAutomationDeviceValueKey="message", homeAutomationDeviceTextValueMaximumLength=20, readOnly=False)
        ]
        rebuilt = HomeAutomationDevice.__init_from_json__(HomeAutomationDevice(homeAutomationDeviceValues=values).to_json())
        assert rebuilt.homeAutomationDeviceValues == values
        assert [type(value) for value in rebuilt.homeAutomationDeviceValues] == [HomeAutomationDeviceChoiceValue, HomeAutomationDeviceColorValue, HomeAutomationDeviceTextValue]

        # bad data in a class of the core: its mother does not hide the problem
        data = HomeAutomationDevice(homeAutomationDeviceValues=values).to_dict()
        data["homeAutomationDeviceValues"][1]["valueData"]["homeAutomationDeviceValueConfirmed"] = "red"
        with self.assertRaises(TypeError):
            HomeAutomationDevice.__init_from_dict__(data)

    def test_value_whose_class_is_unknown(self):
        assert HomeAutomationDevice.get_value_class("HomeAutomationDeviceNumberValue") is HomeAutomationDeviceNumberValue
        for name in ("Unknown", "MainClass", "HomeAutomationDevice"):
            assert HomeAutomationDevice.get_value_class(name) is None

        self.instance.homeAutomationDeviceValues = self.create_values()
        data = self.instance.to_dict()
        names = ["ValueOfADisabledMod"] + data["homeAutomationDeviceValues"][0]["valueClassesNames"]
        data["homeAutomationDeviceValues"][0]["valueClassesNames"] = names

        # loaded with its mother, and saved with the names of its real classes
        device = HomeAutomationDevice.__init_from_dict__(data)
        assert type(device.get_value("switch")) is HomeAutomationDeviceBooleanValue
        assert device.to_dict()["homeAutomationDeviceValues"][0]["valueClassesNames"] == names

        # the class of a mod which fails is replaced by its mother
        class FailingValue(HomeAutomationDeviceBooleanValue):
            def __init__(self, **attributes):
                raise RuntimeError("bad mod")

        data["homeAutomationDeviceValues"][0]["valueClassesNames"] = ["FailingValue"] + names[1:]
        assert type(HomeAutomationDevice.__init_from_dict__(data).get_value("switch")) is HomeAutomationDeviceBooleanValue

    def test_falsified_values(self):
        self.instance.homeAutomationDeviceValues = self.create_values()
        data = self.instance.to_dict()
        value = data["homeAutomationDeviceValues"][0]

        for badValues, error in (("bad", TypeError), ([value, value], TypeError), ([value | {"valueClassesNames": "bad"}], TypeError), ([value | {"valueClassesNames": [1]}], TypeError),
                                 ([value | {"valueClassesNames": ["MainClass"]}], ValueError), ([value | {"valueClassesNames": []}], ValueError), ([{}], KeyError),
                                 ([value | {"valueData": value["valueData"] | {"homeAutomationDeviceValueConfirmed": 1}}], TypeError)):
            with self.assertRaises(error):
                HomeAutomationDevice.__init_from_dict__(data | {"homeAutomationDeviceValues": badValues})
            assert self.instance.from_dict(data | {"homeAutomationDeviceValues": badValues}) == False
            assert self.instance.to_dict() == data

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

        self.instance.homeAutomationDeviceValues = self.create_values()
        assert "homeAutomationDeviceValues: ['switch', 'brightness', 'firmware']" in str(self.instance)

        self.instance._homeAutomationDeviceName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT

    def test_attributes_of_the_user(self):
        values = {value.homeAutomationDeviceValueKey: value for value in self.instance.get_attributes_values()}
        assert list(values) == ["homeAutomationDeviceName", "homeAutomationDeviceRole", "homeAutomationDeviceManufacturer", "homeAutomationDeviceModel", "isActive"]
        assert values["homeAutomationDeviceRole"].get_choice_name("") == "unknown"
        assert [choice["value"] for choice in values["homeAutomationDeviceRole"].homeAutomationDeviceValueChoices][1:] == HOME_AUTOMATION_ROLES

        # role of a mod: it is added to the list
        self.instance.homeAutomationDeviceRole = "aquarium"
        role = self.instance.get_attributes_values()[1]
        assert (role.homeAutomationDeviceValueChoices[-1], role.homeAutomationDeviceValueConfirmed) == ({"value": "aquarium", "name": "aquarium"}, "aquarium")

        # places given by the program, a place without name is not proposed
        rooms = [Room(placeName="Kitchen", readOnly=False), Room(readOnly=False)]
        place = self.instance.get_attributes_values(rooms)[1]
        assert place.homeAutomationDeviceValueKey == "homeAutomationDevicePlaceId"
        assert place.homeAutomationDeviceValueChoices == [{"value": "", "name": "unknown"}, {"value": rooms[0].placeId, "name": "Kitchen"}]

    def test_get_control_right(self):
        rights = {
            "": {HomeAutomationDevice: "controlDevices", LightBulb: "controlLights", ThermostatController: "controlHeating", LockController: "openDoors", SirenController: "controlAlarm"},
            "doorOpening": {HomeAutomationDevice: "openDoors", LightBulb: "openDoors", ThermostatController: "openDoors", LockController: "openDoors", SirenController: "controlAlarm"},
            # a wrong role never makes a lock or a siren easier to control
            "lighting": {HomeAutomationDevice: "controlLights", LockController: "openDoors", SirenController: "controlAlarm"},
            "role of a mod": {HomeAutomationDevice: "controlDevices"}
        }

        for role, classes in rights.items():
            for deviceClass, right in classes.items():
                assert deviceClass(homeAutomationDeviceRole=role).get_control_right() == right, (role, deviceClass)

        assert [CoverController(homeAutomationDeviceRole="shutter", coverType=coverType).get_control_right() for coverType in ["", COVER_GARAGE_DOOR, COVER_GATE]] == ["controlShutters", "openDoors", "openDoors"]
        assert MultiDevice(homeAutomationDeviceRole="lighting", multiDeviceParts=[LightBulb()]).get_control_right() == "controlLights"
        assert MultiDevice(homeAutomationDeviceRole="lighting", multiDeviceParts=[LightBulb(), LockController()]).get_control_right() == "openDoors"
