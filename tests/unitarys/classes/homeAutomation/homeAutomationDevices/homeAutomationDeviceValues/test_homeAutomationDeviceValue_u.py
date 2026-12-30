"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import *
from tests.commons.commonClassTests_u import *

class Test_homeAutomationDeviceValue_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValue

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                static methods
                properties
                copies of the choices
                check methods
                choices conformity
                value conformity
                request methods
                request methods of a locked class
                impossible request
                confirmed value
                get_choice_name
                get_hidden_attributes_names
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = HomeAutomationDeviceValue

    def setUp(self):
        self.choices = [{"value": 1, "name": "bell"}, {"value": 2, "name": "alarm"}]
        self.values = {
            "homeAutomationDeviceValueKey": "sound",
            "homeAutomationDeviceValueName": "sound of the siren",
            "homeAutomationDeviceValueConfirmed": 1,
            "homeAutomationDeviceValueRequested": 2,
            "homeAutomationDeviceValueChoices": self.choices,
            "homeAutomationDeviceValueIsReadable": False,
            "homeAutomationDeviceValueIsWritable": True,
            "homeAutomationDeviceValueIsSecret": True,
            "homeAutomationDeviceValueIsAdvanced": True
        }
        # value refused by each attribute
        self.badValues = {name: "bad" for name in self.values} | {"homeAutomationDeviceValueKey": "a\nb", "homeAutomationDeviceValueName": "a\nb", "homeAutomationDeviceValueConfirmed": [1], "homeAutomationDeviceValueRequested": 3}
        self.instance = HomeAutomationDeviceValue(**self.values, id=1, readOnly=False, tags=["testTag"])

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert self.instance.classType == "HomeAutomationDeviceValue"
        assert self.instance.isConform == True

    def test_creation(self):
        for name in self.values:
            assert getattr(self.instance, name) == self.values[name], name

        value = HomeAutomationDeviceValue()
        assert value.readOnly == True
        assert (value.homeAutomationDeviceValueKey, value.homeAutomationDeviceValueName, value.homeAutomationDeviceValueChoices) == ("", "", [])
        assert (value.homeAutomationDeviceValueConfirmed, value.homeAutomationDeviceValueRequested) == (None, None)
        assert (value.homeAutomationDeviceValueIsReadable, value.homeAutomationDeviceValueIsWritable) == (True, False)
        assert (value.homeAutomationDeviceValueIsSecret, value.homeAutomationDeviceValueIsAdvanced) == (False, False)

    def test_creation_with_bad_values(self):
        for name in self.badValues:
            with self.assertRaises(TypeError):
                HomeAutomationDeviceValue(**(self.values | {name: self.badValues[name]}))

        # a value which can not be changed can not be asked
        with self.assertRaises(TypeError):
            HomeAutomationDeviceValue(homeAutomationDeviceValueRequested=1)

    def test_static_methods(self):
        for check, maxLength in ((HomeAutomationDeviceValue.check_name_conformity, 100), (HomeAutomationDeviceValue.check_key_conformity, 200)):
            for text in ("luminosité", "38-0-currentValue", "a" * maxLength):
                assert check(text) == True, text
            for text in ("", " a", "a\n", "a" * (maxLength + 1), 1, None):
                assert check(text) == False, text

        for value in (True, False, 0, -5, 20.5, "", "text", "a" * 1000):
            assert HomeAutomationDeviceValue.check_value_type_conformity(value) == True, value
        for value in (None, [], {}, float("inf"), float("nan"), "a" * 1001, b"a"):
            assert HomeAutomationDeviceValue.check_value_type_conformity(value) == False

        for first, second, result in ((1, 1, True), (20, 20.0, True), (True, True, True), (True, 1, False), (0, False, False), ("1", 1, False)):
            assert HomeAutomationDeviceValue.compare_values(first, second) == result, (first, second)

    def test_properties(self):
        values = {"Name": "newName", "Confirmed": "text", "Requested": 1, "Choices": [{"value": 1, "name": "one"}], "IsReadable": True, "IsWritable": True, "IsSecret": False, "IsAdvanced": False}

        for shortName, value in values.items():
            name = f"homeAutomationDeviceValue{shortName}"
            version = self.instance.instanceVersion
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value
            assert self.instance.instanceVersion == version + 1

            with self.assertRaises(TypeError):
                setattr(self.instance, name, self.badValues[name])
            assert getattr(self.instance, name) == value

        for shortName, value in (("Name", ""), ("Confirmed", None), ("Requested", None), ("Choices", [])):
            setattr(self.instance, f"homeAutomationDeviceValue{shortName}", value)
            assert getattr(self.instance, f"homeAutomationDeviceValue{shortName}") == value

        # the key never changes
        with self.assertRaises(PermissionError):
            self.instance.homeAutomationDeviceValueKey = "newKey"

        self.instance.lock()

        for shortName, value in values.items():
            with self.assertRaises(PermissionError):
                setattr(self.instance, f"homeAutomationDeviceValue{shortName}", value)

    def test_copies_of_the_choices(self):
        self.choices[0]["name"] = "changed"
        self.instance.homeAutomationDeviceValueChoices[0]["name"] = "changed"
        assert self.instance.get_choice_name(1) == "bell"

        self.instance.homeAutomationDeviceValueChoices = self.choices
        self.choices[0]["name"] = "changed again"
        assert self.instance.get_choice_name(1) == "changed"

    def test_check_methods(self):
        for name in self.values:
            value = HomeAutomationDeviceValue()
            assert getattr(value, f"check_{name}_conformity")() == True
            setattr(value, f"_{name}", self.badValues[name])
            assert getattr(value, f"check_{name}_conformity")() == False
            assert value.check_attributes_conformity() == False

        value = HomeAutomationDeviceValue()
        value._id = "bad"
        assert value.check_attributes_conformity() == False

    def test_choices_conformity(self):
        for choices in ([], self.choices, [{"value": 1, "name": "a"}, {"value": True, "name": "b"}, {"value": "1", "name": "c"}]):
            assert self.instance.check_choices_conformity(choices) == True

        for choices in (None, (), [1], [{"value": 1}], [{"value": 1, "name": "a", "extra": 1}], [{"value": None, "name": "a"}], [{"value": 1, "name": ""}], [{"value": 1, "name": "a"}, {"value": 1.0, "name": "b"}]):
            assert self.instance.check_choices_conformity(choices) == False, choices

    def test_value_conformity(self):
        for value, result in ((1, True), (2, True), (3, False), (True, False), ("1", False), (None, False)):
            assert self.instance.check_value_conformity(value) == result, value
            assert self.instance.check_request_conformity(value) == result, value

        self.instance.homeAutomationDeviceValueIsWritable = False
        assert self.instance.check_request_conformity(1) == False
        # without choices
        assert HomeAutomationDeviceValue().check_value_conformity("text") == True

    def test_request_methods(self):
        assert self.instance.is_waiting() == True
        assert self.instance.cancel_request() == True
        assert (self.instance.is_waiting(), self.instance.homeAutomationDeviceValueRequested) == (False, None)
        assert self.instance.cancel_request() == False

        for value in (3, None, [1]):
            assert self.instance.request_value(value) == False
            assert self.instance.is_waiting() == False

        assert self.instance.request_value(2) == True
        assert (self.instance.homeAutomationDeviceValueConfirmed, self.instance.homeAutomationDeviceValueRequested) == (1, 2)

        self.instance.homeAutomationDeviceValueIsWritable = False
        assert self.instance.request_value(1) == False

    def test_request_methods_of_a_locked_class(self):
        self.instance.lock()
        data = self.instance.to_dict()

        assert self.instance.request_value(1) == False
        assert self.instance.cancel_request() == False
        assert self.instance.confirm_value(2) == False
        assert self.instance.to_dict() == data

    def test_impossible_request(self):
        assert self.instance.cancel_impossible_request() == False
        assert self.instance.is_waiting() == True

        # the choice asked still exists, then disappears
        self.instance.homeAutomationDeviceValueChoices = [{"value": 2, "name": "alarm"}]
        assert self.instance.is_waiting() == True
        self.instance.homeAutomationDeviceValueChoices = [{"value": 1, "name": "bell"}]
        assert self.instance.is_waiting() == False

        self.instance.request_value(1)
        self.instance.homeAutomationDeviceValueIsWritable = False
        assert self.instance.is_waiting() == False
        assert self.instance.isConform == True

    def test_confirmed_value(self):
        # an other value than the one asked, out of the choices: the device is right
        assert self.instance.confirm_value(7) == True
        assert (self.instance.homeAutomationDeviceValueConfirmed, self.instance.is_waiting()) == (7, True)

        assert self.instance.confirm_value([2]) == False
        assert self.instance.confirm_value(None) == False
        assert self.instance.homeAutomationDeviceValueConfirmed == 7

        assert self.instance.confirm_value(2) == True
        assert (self.instance.homeAutomationDeviceValueConfirmed, self.instance.is_waiting()) == (2, False)
        assert self.instance.confirm_value(2) == True

    def test_get_choice_name(self):
        for value, name in ((1, "bell"), (2, "alarm"), (3, ""), (True, ""), (None, "")):
            assert self.instance.get_choice_name(value) == name

    def test_get_hidden_attributes_names(self):
        assert self.instance.get_hidden_attributes_names() == ["homeAutomationDeviceValueConfirmed", "homeAutomationDeviceValueRequested"]
        assert HomeAutomationDeviceValue().get_hidden_attributes_names() == []

    def test_update(self):
        # the value asked is given before the choices and the right to write that it needs
        value = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="sound", readOnly=False)
        updateData = {"homeAutomationDeviceValueRequested": 2} | self.values | {"description": "updated", "unknown": 1}
        assert value.update(updateData) == True
        for name in self.values:
            assert getattr(value, name) == self.values[name], name
        assert value.description == "updated"

        # the key never changes
        assert value.update({"homeAutomationDeviceValueKey": "newKey"}) == False
        assert value.homeAutomationDeviceValueKey == "sound"
        assert value.update("bad") == False
        with self.assertRaises(TypeError):
            value.update({"homeAutomationDeviceValueRequested": 3})

        value.lock()
        assert value.update({"homeAutomationDeviceValueName": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.instance.to_dict()
        for name in self.values:
            assert data[name] == self.values[name], name

        value = HomeAutomationDeviceValue(homeAutomationDeviceValueIsWritable=True, homeAutomationDeviceValueRequested="old", readOnly=False)
        assert value.from_dict(data) == True
        assert value.to_dict() == data

        for badData in [data | {"homeAutomationDeviceValueName": "refused", name: self.badValues[name]} for name in self.badValues] + [{"homeAutomationDeviceValueKey": "refused"}, "bad"]:
            assert value.from_dict(badData) == False
            assert value.to_dict() == data

        self.instance.lock()
        assert self.instance.from_dict(data) == False
        value._homeAutomationDeviceValueName = 1
        assert value.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        assert "homeAutomationDeviceValueKey: sound" in text
        assert "homeAutomationDeviceValueConfirmed: hidden" in text
        assert "homeAutomationDeviceValueRequested: hidden" in text

        self.instance.homeAutomationDeviceValueIsSecret = False
        text = str(self.instance)
        assert "homeAutomationDeviceValueConfirmed: 1\n" in text
        assert "homeAutomationDeviceValueRequested: 2\n" in text

        self.instance._homeAutomationDeviceValueName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT
