"""extra import"""
from unittest import mock

"""core imports"""
from globalValues import NOT_CONFORM_TEXT
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.protocolDevices.protocolDevice import ProtocolDevice
from tests.commons.commonClassTests_u import *

class CommonProtocolDeviceTests_u(CommonClassTests_u):
    """
        unitary tests shared by ProtocolDevice and its daughters

            heritage:
                CommonClassTests_u

            each test class inherit of this class and give:
                coreClass: class to test
                attributes: attributes of the class {name: (value, bad values)}
                defaultValues: values of these attributes in a new instance

            test list (in addition to the inherited tests):
                creation
                creation with bad values
                properties
                check methods
                update
                to_dict and from_dict
                refusal of the mother
                __str__
                sleep
                ProtocolDevice saved with its device
    """

    attributes = {}
    defaultValues = {}

    def setUp(self):
        self.instance = self.coreClass(**self.get_attributes_values(), id=1, readOnly=False, tags=["testTag"])

    def get_attributes_values(self):
        """
            method used for get the attributes of the class and their values
        """
        return {name: self.attributes[name][0] for name in self.attributes}

    def test_protocol_creation(self):
        protocolDevice = self.coreClass()
        assert isinstance(protocolDevice, ProtocolDevice)
        assert (protocolDevice.classType, protocolDevice.className, protocolDevice.readOnly, protocolDevice.isConform) == (self.coreClass.__name__, self.coreClass.__name__, True, True)
        assert self.defaultValues.keys() == self.attributes.keys()

        for name, value in self.get_attributes_values().items():
            assert getattr(self.instance, name) == value, name
            assert getattr(protocolDevice, name) == self.defaultValues[name], name

    def test_protocol_creation_with_bad_values(self):
        for name, (value, badValues) in self.attributes.items():
            for badValue in badValues:
                with self.assertRaises(TypeError):
                    self.coreClass(**{name: badValue})
        with self.assertRaises(TypeError):
            self.coreClass(id="bad")

    def test_protocol_properties(self):
        protocolDevice = self.coreClass(readOnly=False)

        for name, (value, badValues) in self.attributes.items():
            setattr(protocolDevice, name, value)
            for badValue in badValues:
                with self.assertRaises(TypeError):
                    setattr(protocolDevice, name, badValue)
            assert getattr(protocolDevice, name) == value

        protocolDevice.lock()

        for name, value in self.get_attributes_values().items():
            with self.assertRaises(PermissionError):
                setattr(protocolDevice, name, value)

    def test_protocol_check_methods(self):
        for name, (value, badValues) in self.attributes.items():
            protocolDevice = self.coreClass()
            assert getattr(protocolDevice, f"check_{name}_conformity")() == True
            setattr(protocolDevice, f"_{name}", badValues[0])
            assert getattr(protocolDevice, f"check_{name}_conformity")() == protocolDevice.check_attributes_conformity() == False
            assert protocolDevice.to_dict() == {}

        protocolDevice = self.coreClass()
        protocolDevice._id = "bad"
        assert protocolDevice.check_attributes_conformity() == False

    def test_protocol_update(self):
        protocolDevice = self.coreClass(readOnly=False)
        values = {"description": "newDescription", **self.get_attributes_values()}
        assert protocolDevice.update({**values, "unknown": 1}) == True
        for name, value in values.items():
            assert getattr(protocolDevice, name) == value
        # only the attributes of the class: the mother has nothing to update
        assert protocolDevice.update({name: value for name, value in values.items() if name in self.attributes}) == True
        assert protocolDevice.update({"unknown": 1}) == protocolDevice.update("bad") == False
        protocolDevice.lock()
        assert protocolDevice.update(values) == False

    def test_protocol_dict(self):
        data = self.instance.to_dict()
        for name, value in self.get_attributes_values().items():
            assert data[name] == value

        protocolDevice = self.coreClass(readOnly=False)
        assert protocolDevice.from_dict(data) == True
        for name, value in self.get_attributes_values().items():
            assert getattr(protocolDevice, name) == value

        # a bad data changes nothing
        savedData = protocolDevice.to_dict()
        for badData in [{**data, "id": "bad"}, "bad", {}] + [{**data, name: self.attributes[name][1][0]} for name in self.attributes]:
            assert protocolDevice.from_dict(badData) == False
            assert protocolDevice.to_dict() == savedData
        assert self.coreClass().from_dict(data) == False

    def test_protocol_refusal_of_the_mother(self):
        with mock.patch.object(self.coreClass.__mro__[1], "to_dict", return_value=False):
            assert self.coreClass().to_dict() == {}

    def test_protocol_str(self):
        for name, value in self.get_attributes_values().items():
            assert f"{name}: {value}" in str(self.instance)
        self.instance._id = "bad"
        assert str(self.instance) == NOT_CONFORM_TEXT

    def test_protocol_sleep(self):
        for isListening, interval, wakesUpAlone, onlyWakesUpWhenUsed in [(True, 0, False, False), (True, 60, False, False), (False, 3600, True, False), (False, 0, False, True)]:
            protocolDevice = self.coreClass(protocolDeviceIsListening=isListening, protocolDeviceWakeUpInterval=interval)
            assert (protocolDevice.wakes_up_alone(), protocolDevice.only_wakes_up_when_used()) == (wakesUpAlone, onlyWakesUpWhenUsed)

    def test_protocol_saved_with_its_device(self):
        device = HomeAutomationDevice(homeAutomationDeviceProtocolDevice=self.instance)
        assert device.homeAutomationDeviceProtocolName == self.instance.protocolDeviceProtocolName
        savedProtocolDevice = HomeAutomationDevice.__init_from_dict__(device.to_dict()).homeAutomationDeviceProtocolDevice
        assert type(savedProtocolDevice) is self.coreClass
        assert savedProtocolDevice == self.instance
