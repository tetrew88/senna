"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceColorValue import *

class Test_homeAutomationDeviceColorValue_s(unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceColorValue

            test list:
                a falsified data can not replace a color
                a text can not be hidden after a color
    """

    def setUp(self):
        self.instance = HomeAutomationDeviceColorValue(homeAutomationDeviceValueKey="color", homeAutomationDeviceValueConfirmed="#FF8800", homeAutomationDeviceValueRequested="#0000ff", homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_security_falsified_data(self):
        data = self.instance.to_dict()

        for value in ("red", 16711680, ["#ff0000"], "#ff0000; reboot"):
            for name in ("homeAutomationDeviceValueConfirmed", "homeAutomationDeviceValueRequested"):
                assert self.instance.from_dict(data | {name: value}) == False
                with self.assertRaises(TypeError):
                    HomeAutomationDeviceColorValue.__init_from_dict__(data | {name: value})
        assert self.instance.to_dict() == data

    def test_security_text_after_a_color(self):
        for value in ("#ff0000\n", "#ff0000\nERROR false line", "#ff0000\x00", "#" + "\u0661" * 6):
            assert self.instance.confirm_value(value) == False
        assert self.instance.homeAutomationDeviceValueConfirmed == "#FF8800"
