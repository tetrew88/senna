"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceTextValue import *

class Test_homeAutomationDeviceTextValue_s(unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTextValue

            test list:
                a secret code is never in a text of the class
                a text can not write a false line in a log
                a falsified data can not ask a refused text
    """

    def setUp(self):
        self.instance = HomeAutomationDeviceTextValue(homeAutomationDeviceTextValueMinimumLength=4, homeAutomationDeviceTextValueMaximumLength=10, homeAutomationDeviceValueKey="code", homeAutomationDeviceValueConfirmed="4821", homeAutomationDeviceValueRequested="0042", homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_security_secret_code(self):
        self.instance.homeAutomationDeviceValueIsSecret = True
        for text in (str(self.instance), repr(self.instance)):
            assert "4821" not in text
            assert "0042" not in text

    def test_security_text_on_several_lines(self):
        self.instance.confirm_value("a\nERROR")
        assert "\nERROR" not in str(self.instance)

    def test_security_falsified_data(self):
        data = self.instance.to_dict()

        for badData in ({"homeAutomationDeviceValueRequested": "1"}, {"homeAutomationDeviceValueRequested": "a" * 5000}, {"homeAutomationDeviceTextValueMaximumLength": 10 ** 9}, {"homeAutomationDeviceTextValueMinimumLength": 5}):
            assert self.instance.from_dict(data | badData) == False
            assert self.instance.to_dict() == data
            with self.assertRaises(TypeError):
                HomeAutomationDeviceTextValue.__init_from_dict__(data | badData)
