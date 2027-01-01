"""extra import"""
from unittest import mock

"""core imports"""
from globalValues import NOT_CONFORM_TEXT
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool
from tests.commons.commonClassTests_u import *

class CommonDeviceTests_u(CommonClassTests_u):
    """
        unitary tests shared by the classes which inherit of HomeAutomationDevice: switches, lights, sensors...

            heritage:
                CommonClassTests_u

            each test class inherit of this class and give:
                coreClass: class to test
                mothers: classes that it must inherit
                valuesKeys: keys of the values that a new device has
                role: role of a new device
                attributes: attributes added by the class {name: (value, bad values)}

            test list (in addition to the inherited tests):
                creation
                creation with bad values
                properties
                check methods
                update
                to_dict and from_dict
                refusal of the mother
                __str__
                values given and removed values
                device found again by the tool
                attributes that the user can change
    """

    mothers = ()
    valuesKeys = []
    role = ""
    attributes = {}

    def setUp(self):
        self.instance = self.coreClass(**self.get_attributes_values(), homeAutomationDeviceName="testDevice", id=1, readOnly=False, tags=["testTag"])

    def get_attributes_values(self):
        """
            method used for get the attributes of the class and their values
        """
        return {name: self.attributes[name][0] for name in self.attributes}

    def get_values_keys(self, device):
        """
            method used for get the keys of the values of a device
        """
        return [value.homeAutomationDeviceValueKey for value in device.homeAutomationDeviceValues]

    def test_device_creation(self):
        device = self.coreClass()
        assert (device.classType, device.className) == (self.coreClass.__name__, self.coreClass.__name__)
        assert (device.readOnly, device.isConform, device.homeAutomationDeviceRole) == (True, True, self.role)
        assert self.get_values_keys(device) == self.valuesKeys
        for mother in (HomeAutomationDevice, *self.mothers):
            assert isinstance(device, mother), mother

        for name, value in self.get_attributes_values().items():
            assert getattr(self.instance, name) == value, name
            assert getattr(device, name) in (0, ""), name

    def test_device_creation_with_bad_values(self):
        with self.assertRaises(TypeError):
            self.coreClass(homeAutomationDeviceName=1)
        with self.assertRaises(TypeError):
            self.coreClass(homeAutomationDeviceValues="bad")

        for name, (value, badValues) in self.attributes.items():
            for badValue in badValues:
                with self.assertRaises(TypeError):
                    self.coreClass(**{name: badValue})

    def test_device_properties(self):
        device = self.coreClass(readOnly=False)

        for name, (value, badValues) in self.attributes.items():
            setattr(device, name, value)
            assert getattr(device, name) == value
            for badValue in badValues:
                with self.assertRaises(TypeError):
                    setattr(device, name, badValue)
            assert getattr(device, name) == value

        device.lock()

        for name, value in self.get_attributes_values().items():
            with self.assertRaises(PermissionError):
                setattr(device, name, value)

    def test_device_check_methods(self):
        for name, (value, badValues) in self.attributes.items():
            device = self.coreClass()
            assert getattr(device, f"check_{name}_conformity")() == True
            setattr(device, f"_{name}", badValues[0])
            assert getattr(device, f"check_{name}_conformity")() == device.check_attributes_conformity() == False
            assert device.to_dict() == {}

        device = self.coreClass()
        device._id = "bad"
        assert device.check_attributes_conformity() == False

    def test_device_update(self):
        device = self.coreClass(readOnly=False)
        values = {"homeAutomationDeviceName": "newName", **self.get_attributes_values()}
        assert device.update({**values, "unknown": 1}) == True
        for name, value in values.items():
            assert getattr(device, name) == value
        # only the attributes added by the class: the mother has nothing to update
        assert device.update(self.get_attributes_values()) == (self.attributes != {})
        assert device.update({"unknown": 1}) == device.update("bad") == False
        device.lock()
        assert device.update(values) == False

    def test_device_dict(self):
        data = self.instance.to_dict()
        for name, value in self.get_attributes_values().items():
            assert data[name] == value

        device = self.coreClass(readOnly=False)
        assert device.from_dict(data) == True
        assert (device.homeAutomationDeviceName, self.get_values_keys(device)) == ("testDevice", self.get_values_keys(self.instance))
        for name, value in self.get_attributes_values().items():
            assert getattr(device, name) == value

        # a bad data changes nothing
        savedData = device.to_dict()
        for badData in [{**data, "homeAutomationDeviceName": 1}, "bad", {}] + [{**data, name: self.attributes[name][1][0]} for name in self.attributes]:
            assert device.from_dict(badData) == False
            assert device.to_dict() == savedData
        assert self.coreClass().from_dict(data) == False

    def test_device_refusal_of_the_mother(self):
        # the mother gives no data: nothing is saved, an incomplete device would lose its informations
        with mock.patch.object(self.coreClass.__mro__[1], "to_dict", return_value=False):
            assert not self.coreClass().to_dict()

    def test_device_str(self):
        text = str(self.instance)
        assert "homeAutomationDeviceName: testDevice" in text
        for name, value in self.get_attributes_values().items():
            assert f"{name}: {value}" in text
        self.instance._id = "bad"
        assert str(self.instance) == NOT_CONFORM_TEXT

    def test_device_values(self):
        for key in self.valuesKeys:
            # a value given to the device replaces the one of the class
            value = self.coreClass().get_value(key)
            value.unlock()
            value.homeAutomationDeviceValueName = "testValue"
            device = self.coreClass(homeAutomationDeviceValues=[value], readOnly=False)
            assert sorted(self.get_values_keys(device)) == sorted(self.valuesKeys)
            assert device.get_value(key).homeAutomationDeviceValueName == "testValue"

            # a value that the real device does not have stays removed
            assert device.remove_value(key) == True
            assert self.coreClass.__init_from_dict__(device.to_dict()).have_value(key) == False

        # two devices never share a value
        for first, second in zip(self.coreClass(readOnly=False).homeAutomationDeviceValues, self.coreClass(readOnly=False).homeAutomationDeviceValues):
            assert first is not second

    def test_device_found_by_the_tool(self):
        device = HomeAutomationDeviceTool.build_device(HomeAutomationDeviceTool.get_device_record(self.instance))
        assert type(device) is self.coreClass
        assert device == self.instance

    def test_attributes_of_the_user(self):
        attributesValues = self.instance.get_attributes_values()
        keys = self.get_keys(attributesValues)
        assert keys[0] == "homeAutomationDeviceName"
        assert len(set(keys)) == len(keys)

        # the attributes of the class are in the list, except the ones which never change
        for name in self.attributes:
            if name not in ["buttonsCount", "multiDeviceParts"]:
                assert name in keys

        # each content is accepted by the device
        for value in attributesValues:
            key = value.homeAutomationDeviceValueKey
            assert value.homeAutomationDeviceValueConfirmed == getattr(self.instance, key)
            assert value.check_request_conformity(value.homeAutomationDeviceValueConfirmed) == True
            assert self.instance.update({key: value.homeAutomationDeviceValueConfirmed}) == True

        # they are never mixed with the values of the device
        assert set(keys).isdisjoint(self.get_values_keys(self.instance))

    def get_keys(self, values: list):
        return [value.homeAutomationDeviceValueKey for value in values]
