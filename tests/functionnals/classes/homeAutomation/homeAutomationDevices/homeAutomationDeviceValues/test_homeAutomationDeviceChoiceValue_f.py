"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceChoiceValue import *

class Test_homeAutomationDeviceChoiceValue_f(unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceChoiceValue

            test scenarios:
                1. The user chooses a mode of heating in a list
                2. The device loses a mode after an update
    """

    def setUp(self):
        self.choices = [{"value": 0, "name": "off"}, {"value": 1, "name": "comfort"}, {"value": 11, "name": "economy"}]
        self.instance = HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueKey="mode", homeAutomationDeviceValueConfirmed=1, homeAutomationDeviceValueChoices=self.choices, homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_functional_mode_of_heating(self):
        assert "economy" in self.instance.get_choices_names()
        assert self.instance.request_choice("economy") == True
        assert (self.instance.get_confirmed_choice_name(), self.instance.get_requested_choice_name()) == ("comfort", "economy")

        # the device only knows the value
        assert self.instance.confirm_value(11) == True
        assert (self.instance.get_confirmed_choice_name(), self.instance.is_waiting()) == ("economy", False)

    def test_functional_lost_mode(self):
        self.instance.request_choice("economy")
        self.instance.homeAutomationDeviceValueChoices = self.choices[:2]
        assert self.instance.is_waiting() == False
        assert self.instance.request_choice("economy") == False
