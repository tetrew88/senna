"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceChoiceValue import *
from tests.commons.commonClassTests_u import *

class Test_homeAutomationDeviceChoiceValue_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceChoiceValue

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                choices conformity
                value conformity
                names of the choices
                request_choice
    """

    coreClass = HomeAutomationDeviceChoiceValue

    def setUp(self):
        self.choices = [{"value": 0, "name": "off"}, {"value": 1, "name": "comfort"}, {"value": 11, "name": "economy"}]
        self.instance = HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueKey="mode", homeAutomationDeviceValueConfirmed=1, homeAutomationDeviceValueRequested=11, homeAutomationDeviceValueChoices=self.choices, homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.instance, HomeAutomationDeviceValue)
        assert self.instance.classType == "HomeAutomationDeviceChoiceValue"
        assert self.instance.isConform == True

    def test_choices_conformity(self):
        for choices in ([], self.choices):
            assert self.instance.check_choices_conformity(choices) == True

        # two choices with the same name, then with the same value
        for choices in ([{"value": 0, "name": "off"}, {"value": 1, "name": "off"}], [{"value": 0, "name": "off"}, {"value": 0, "name": "on"}], "bad"):
            assert self.instance.check_choices_conformity(choices) == False
            with self.assertRaises(TypeError):
                HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueChoices=choices)

    def test_value_conformity(self):
        for value, result in ((0, True), (11, True), (2, False), ("off", False), (None, False)):
            assert self.instance.check_value_conformity(value) == result, value

        # without choices, nothing can be asked
        value = HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueIsWritable=True, readOnly=False)
        assert value.isConform == True
        assert value.request_value(1) == False
        self.instance.homeAutomationDeviceValueChoices = []
        assert self.instance.is_waiting() == False

    def test_names_of_the_choices(self):
        assert self.instance.get_choices_names() == ["off", "comfort", "economy"]
        assert (self.instance.get_confirmed_choice_name(), self.instance.get_requested_choice_name()) == ("comfort", "economy")

        value = HomeAutomationDeviceChoiceValue()
        assert (value.get_choices_names(), value.get_confirmed_choice_name(), value.get_requested_choice_name()) == ([], "", "")

        # out of the choices: the device is right, but the name is unknown
        assert self.instance.confirm_value(5) == True
        assert self.instance.get_confirmed_choice_name() == ""

    def test_request_choice(self):
        assert self.instance.request_choice("off") == True
        assert self.instance.homeAutomationDeviceValueRequested == 0
        for name in ("holiday", "", None, 1):
            assert self.instance.request_choice(name) == False
        assert self.instance.homeAutomationDeviceValueRequested == 0

        self.instance.lock()
        assert self.instance.request_choice("comfort") == False
