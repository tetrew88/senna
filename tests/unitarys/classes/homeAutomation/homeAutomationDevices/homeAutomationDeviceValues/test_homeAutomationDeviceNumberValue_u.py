"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import *
from tests.commons.commonClassTests_u import *

class Test_homeAutomationDeviceNumberValue_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceNumberValue

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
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

    coreClass = HomeAutomationDeviceNumberValue

    def setUp(self):
        self.instance = HomeAutomationDeviceNumberValue(homeAutomationDeviceNumberValueUnit="%", homeAutomationDeviceNumberValueMinimum=0, homeAutomationDeviceNumberValueMaximum=99, homeAutomationDeviceValueKey="brightness", homeAutomationDeviceValueConfirmed=10, homeAutomationDeviceValueRequested=50, homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def get_limits(self, value):
        return (value.homeAutomationDeviceNumberValueMinimum, value.homeAutomationDeviceNumberValueMaximum)

    def test_class_conformity(self):
        assert isinstance(self.instance, HomeAutomationDeviceValue)
        assert self.instance.classType == "HomeAutomationDeviceNumberValue"
        assert self.instance.isConform == True

    def test_creation(self):
        assert self.instance.homeAutomationDeviceNumberValueUnit == "%"
        assert self.get_limits(self.instance) == (0, 99)
        assert self.instance.homeAutomationDeviceValueRequested == 50

        value = HomeAutomationDeviceNumberValue()
        assert (value.homeAutomationDeviceNumberValueUnit, value.readOnly) == ("", True)
        assert self.get_limits(value) == (None, None)

    def test_creation_with_bad_values(self):
        for values in ({"homeAutomationDeviceNumberValueUnit": 1}, {"homeAutomationDeviceNumberValueMinimum": "0"}, {"homeAutomationDeviceNumberValueMaximum": True},
                       {"homeAutomationDeviceNumberValueMinimum": 5, "homeAutomationDeviceNumberValueMaximum": 4}, {"homeAutomationDeviceValueConfirmed": "10"},
                       {"homeAutomationDeviceValueRequested": 5, "homeAutomationDeviceValueIsWritable": True, "homeAutomationDeviceNumberValueMaximum": 4}):
            with self.assertRaises(TypeError):
                HomeAutomationDeviceNumberValue(**values)

    def test_static_methods(self):
        for value in (0, -5, 20.5):
            assert HomeAutomationDeviceNumberValue.check_value_type_conformity(value) == True
        for value in (True, False, "1", None, float("nan"), float("inf")):
            assert HomeAutomationDeviceNumberValue.check_value_type_conformity(value) == False

        for limits in ((None, None), (0, None), (None, 5), (0, 5), (5, 5), (-1.5, 2)):
            assert HomeAutomationDeviceNumberValue.check_limits_conformity(*limits) == True, limits
        for limits in ((5, 0), ("0", 5), (0, "5"), (True, 5), (0, float("inf"))):
            assert HomeAutomationDeviceNumberValue.check_limits_conformity(*limits) == False, limits

    def test_properties(self):
        for shortName, value, badValues in (("Unit", "°C", ("a\n", 1)), ("Minimum", 5, (100, "5")), ("Maximum", 60.5, (4, "5")), ("Unit", "", (None,)), ("Minimum", None, (True,)), ("Maximum", None, (True,))):
            name = f"homeAutomationDeviceNumberValue{shortName}"
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value

            for badValue in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, badValue)
                assert getattr(self.instance, name) == value

        self.instance.lock()
        for shortName, value in (("Unit", "%"), ("Minimum", 0), ("Maximum", 99)):
            with self.assertRaises(PermissionError):
                setattr(self.instance, f"homeAutomationDeviceNumberValue{shortName}", value)

    def test_check_methods(self):
        for name in ("homeAutomationDeviceNumberValueUnit", "homeAutomationDeviceNumberValueMinimum", "homeAutomationDeviceNumberValueMaximum"):
            value = self.instance.clone()
            assert getattr(value, f"check_{name}_conformity")() == True
            setattr(value, f"_{name}", "a\n")
            assert getattr(value, f"check_{name}_conformity")() == False
            assert value.check_attributes_conformity() == False

        self.instance._homeAutomationDeviceValueName = 1
        assert self.instance.check_attributes_conformity() == False

    def test_value_conformity(self):
        for value, result in ((0, True), (99, True), (50.5, True), (-1, False), (100, False), ("50", False), (True, False)):
            assert self.instance.check_value_conformity(value) == result, value
            assert self.instance.request_value(value) == result, value

        assert HomeAutomationDeviceNumberValue().check_value_conformity(-1000) == True

        # out of the limits, given by the device: the device is right
        assert self.instance.confirm_value(255) == True
        assert self.instance.homeAutomationDeviceValueConfirmed == 255

    def test_set_limits(self):
        # one after the other, the minimum 200 would be refused because of the old maximum
        assert self.instance.set_limits(200, 300) == True
        assert self.get_limits(self.instance) == (200, 300)

        for limits in ((5, 0), ("0", 5)):
            assert self.instance.set_limits(*limits) == False
        self.instance.lock()
        assert self.instance.set_limits(0, 1) == False
        assert self.get_limits(self.instance) == (200, 300)

    def test_impossible_request(self):
        self.instance.homeAutomationDeviceNumberValueMaximum = 50
        assert self.instance.is_waiting() == True
        self.instance.homeAutomationDeviceNumberValueMaximum = 49
        assert self.instance.is_waiting() == False

        self.instance.request_value(5)
        self.instance.homeAutomationDeviceNumberValueMinimum = 6
        assert self.instance.is_waiting() == False

        self.instance.request_value(10)
        self.instance.set_limits(20, 30)
        assert self.instance.is_waiting() == False

    def test_update(self):
        assert self.instance.update({"homeAutomationDeviceValueRequested": 250, "homeAutomationDeviceNumberValueMinimum": 200, "homeAutomationDeviceNumberValueMaximum": 300, "homeAutomationDeviceNumberValueUnit": "lux"}) == True
        assert self.get_limits(self.instance) == (200, 300)
        assert (self.instance.homeAutomationDeviceNumberValueUnit, self.instance.homeAutomationDeviceValueRequested) == ("lux", 250)

        assert self.instance.update({"homeAutomationDeviceNumberValueMaximum": None}) == True
        assert self.get_limits(self.instance) == (200, None)
        assert self.instance.update({"homeAutomationDeviceNumberValueMinimum": None}) == True
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False

        with self.assertRaises(TypeError):
            self.instance.update({"homeAutomationDeviceNumberValueMinimum": 5, "homeAutomationDeviceNumberValueMaximum": 4})
        self.instance.lock()
        assert self.instance.update({"homeAutomationDeviceNumberValueUnit": "%"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        assert (data["homeAutomationDeviceNumberValueUnit"], data["homeAutomationDeviceNumberValueMinimum"], data["homeAutomationDeviceNumberValueMaximum"]) == ("%", 0, 99)

        value = HomeAutomationDeviceNumberValue(homeAutomationDeviceNumberValueMinimum=200, readOnly=False)
        assert value.from_dict(data) == True
        assert value.to_dict() == data

        for badData in (data | {"homeAutomationDeviceNumberValueUnit": "refused", "homeAutomationDeviceNumberValueMinimum": 100}, data | {"homeAutomationDeviceNumberValueUnit": "refused", "homeAutomationDeviceValueName": 1}, {}, "bad"):
            assert value.from_dict(badData) == False
            assert value.to_dict() == data

        value.lock()
        assert value.from_dict(data) == False
        self.instance._homeAutomationDeviceNumberValueUnit = 1
        assert self.instance.to_dict() == {}

    def test_refusal_of_the_mother(self):
        with mock.patch.object(HomeAutomationDeviceValue, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        for line in ("homeAutomationDeviceValueKey: brightness", "homeAutomationDeviceNumberValueUnit: %", "homeAutomationDeviceNumberValueMinimum: 0", "homeAutomationDeviceNumberValueMaximum: 99"):
            assert line in text
        self.instance._homeAutomationDeviceNumberValueUnit = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
