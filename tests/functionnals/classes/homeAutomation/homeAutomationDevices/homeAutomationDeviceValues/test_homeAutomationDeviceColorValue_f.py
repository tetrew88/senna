"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceColorValue import *

class Test_homeAutomationDeviceColorValue_f(unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceColorValue

            test scenarios:
                1. The user changes the color of a lamp
                2. The color is saved, then loaded
    """

    def setUp(self):
        self.instance = HomeAutomationDeviceColorValue(homeAutomationDeviceValueKey="color", homeAutomationDeviceValueConfirmed="#FF8800", homeAutomationDeviceValueRequested="#0000ff", homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_functional_color_of_a_lamp(self):
        assert self.instance.request_color(0, 255, 0) == True
        assert self.instance.get_confirmed_color() == {"red": 255, "green": 136, "blue": 0}
        assert self.instance.confirm_value("#00ff00") == True
        assert self.instance.get_confirmed_color() == {"red": 0, "green": 255, "blue": 0}
        assert self.instance.is_waiting() == False

    def test_functional_saved_color(self):
        loaded = HomeAutomationDeviceColorValue.__init_from_json__(self.instance.to_json())
        assert loaded == self.instance
        assert loaded.get_requested_color() == {"red": 0, "green": 0, "blue": 255}
