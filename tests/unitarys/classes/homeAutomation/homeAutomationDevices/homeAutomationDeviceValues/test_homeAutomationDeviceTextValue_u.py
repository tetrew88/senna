"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceTextValue import *
from tests.commons.commonClassTests_u import *

class Test_homeAutomationDeviceTextValue_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTextValue

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                static methods
                properties
                check methods
                value conformity
                set_limits
                impossible request
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = HomeAutomationDeviceTextValue

    def setUp(self):
        self.instance = HomeAutomationDeviceTextValue(homeAutomationDeviceTextValueMinimumLength=4, homeAutomationDeviceTextValueMaximumLength=10, homeAutomationDeviceValueKey="code", homeAutomationDeviceValueConfirmed="4821", homeAutomationDeviceValueRequested="0042", homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def get_limits(self, value):
        return (value.homeAutomationDeviceTextValueMinimumLength, value.homeAutomationDeviceTextValueMaximumLength)

    def test_class_conformity(self):
        assert isinstance(self.instance, HomeAutomationDeviceValue)
        assert self.instance.classType == "HomeAutomationDeviceTextValue"
        assert self.instance.isConform == True

    def test_creation(self):
        assert self.get_limits(self.instance) == (4, 10)
        value = HomeAutomationDeviceTextValue()
        assert (self.get_limits(value), value.readOnly) == ((0, 1000), True)

        for values in ({"homeAutomationDeviceTextValueMinimumLength": "4"}, {"homeAutomationDeviceTextValueMaximumLength": 1001}, {"homeAutomationDeviceTextValueMinimumLength": 5, "homeAutomationDeviceTextValueMaximumLength": 4}, {"homeAutomationDeviceValueConfirmed": 4821},
                       {"homeAutomationDeviceValueRequested": "12345", "homeAutomationDeviceValueIsWritable": True, "homeAutomationDeviceTextValueMaximumLength": 4}):
            with self.assertRaises(TypeError):
                HomeAutomationDeviceTextValue(**values)

    def test_static_methods(self):
        for value in ("", "text", "été", "a" * 1000):
            assert HomeAutomationDeviceTextValue.check_value_type_conformity(value) == True
        for value in ("a" * 1001, 1, True, None, b"text"):
            assert HomeAutomationDeviceTextValue.check_value_type_conformity(value) == False

        for limits in ((0, 0), (0, 1000), (4, 4)):
            assert HomeAutomationDeviceTextValue.check_limits_conformity(*limits) == True
        for limits in ((-1, 5), (5, 4), (0, 1001), (None, 5), (0, None), (True, 5), (0, 5.5)):
            assert HomeAutomationDeviceTextValue.check_limits_conformity(*limits) == False

    def test_properties(self):
        for name, value, badValue in (("homeAutomationDeviceTextValueMinimumLength", 2, 11), ("homeAutomationDeviceTextValueMaximumLength", 20, 1)):
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value
            for refusedValue in (badValue, "5", None):
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, refusedValue)
            assert getattr(self.instance, name) == value

        self.instance.lock()
        for name in ("homeAutomationDeviceTextValueMinimumLength", "homeAutomationDeviceTextValueMaximumLength"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, 5)

    def test_check_methods(self):
        for name in ("homeAutomationDeviceTextValueMinimumLength", "homeAutomationDeviceTextValueMaximumLength"):
            value = self.instance.clone()
            assert getattr(value, f"check_{name}_conformity")() == True
            setattr(value, f"_{name}", "bad")
            assert getattr(value, f"check_{name}_conformity")() == False
            assert value.check_attributes_conformity() == False

        self.instance._homeAutomationDeviceValueName = 1
        assert self.instance.check_attributes_conformity() == False

    def test_value_conformity(self):
        for value, result in (("1234", True), ("1234567890", True), ("123", False), ("12345678901", False), (1234, False), (None, False)):
            assert self.instance.check_value_conformity(value) == result, value
            assert self.instance.request_value(value) == result, value

        # given by the device, too short: the device is right
        assert self.instance.confirm_value("1") == True
        assert self.instance.homeAutomationDeviceValueConfirmed == "1"

    def test_set_limits(self):
        assert self.instance.set_limits(20, 30) == True
        assert self.instance.set_limits(5, 4) == False
        self.instance.lock()
        assert self.instance.set_limits(0, 1) == False
        assert self.get_limits(self.instance) == (20, 30)

    def test_impossible_request(self):
        self.instance.homeAutomationDeviceTextValueMaximumLength = 4
        assert self.instance.is_waiting() == True
        self.instance.homeAutomationDeviceTextValueMaximumLength = 10
        self.instance.homeAutomationDeviceTextValueMinimumLength = 5
        assert self.instance.is_waiting() == False

    def test_update(self):
        assert self.instance.update({"homeAutomationDeviceValueRequested": "a" * 25, "homeAutomationDeviceTextValueMinimumLength": 20, "homeAutomationDeviceTextValueMaximumLength": 30}) == True
        assert (self.get_limits(self.instance), self.instance.homeAutomationDeviceValueRequested) == ((20, 30), "a" * 25)
        assert self.instance.update({"homeAutomationDeviceTextValueMaximumLength": 40}) == True
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"homeAutomationDeviceTextValueMinimumLength": 50})

        self.instance.lock()
        assert self.instance.update({"homeAutomationDeviceTextValueMinimumLength": 0}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert (data["homeAutomationDeviceTextValueMinimumLength"], data["homeAutomationDeviceTextValueMaximumLength"]) == (4, 10)
        value = HomeAutomationDeviceTextValue(readOnly=False)
        assert value.from_dict(data) == True
        assert value.to_dict() == data

        for badData in (data | {"homeAutomationDeviceTextValueMinimumLength": 11}, data | {"homeAutomationDeviceTextValueMinimumLength": 0, "homeAutomationDeviceValueName": 1}, {}, "bad"):
            assert value.from_dict(badData) == False
            assert value.to_dict() == data

        value.lock()
        assert value.from_dict(data) == False
        self.instance._homeAutomationDeviceTextValueMinimumLength = "bad"
        assert self.instance.to_dict() == {}

    def test_refusal_of_the_mother(self):
        with mock.patch.object(HomeAutomationDeviceValue, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        assert "homeAutomationDeviceTextValueMinimumLength: 4" in str(self.instance)
        assert "homeAutomationDeviceTextValueMaximumLength: 10" in str(self.instance)
        self.instance._homeAutomationDeviceTextValueMinimumLength = "bad"
        assert str(self.instance) == NOT_CONFORM_TEXT
