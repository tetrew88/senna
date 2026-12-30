"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceTextValue import *

class Test_homeAutomationDeviceTextValue_f(unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTextValue

            test scenarios:
                1. The code of a door is changed
                2. A message is shown on a screen
    """

    def setUp(self):
        self.instance = HomeAutomationDeviceTextValue(homeAutomationDeviceTextValueMinimumLength=4, homeAutomationDeviceTextValueMaximumLength=10, homeAutomationDeviceValueKey="code", homeAutomationDeviceValueConfirmed="4821", homeAutomationDeviceValueRequested="0042", homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_functional_code_of_a_door(self):
        # the zeros at the beginning are kept: it is a text, not a number
        assert self.instance.homeAutomationDeviceValueRequested == "0042"
        assert self.instance.confirm_value("0042") == True
        assert (self.instance.homeAutomationDeviceValueConfirmed, self.instance.is_waiting()) == ("0042", False)

    def test_functional_message_on_a_screen(self):
        message = HomeAutomationDeviceTextValue(homeAutomationDeviceValueKey="message", homeAutomationDeviceValueIsWritable=True, readOnly=False)
        assert message.request_value("Bonjour,\nil fait 21 °C") == True
        loaded = HomeAutomationDeviceTextValue.__init_from_json__(message.to_json())
        assert loaded.homeAutomationDeviceValueRequested == "Bonjour,\nil fait 21 °C"
        # an empty message clears the screen: it is a request
        assert message.request_value("") == True
        assert message.is_waiting() == True
