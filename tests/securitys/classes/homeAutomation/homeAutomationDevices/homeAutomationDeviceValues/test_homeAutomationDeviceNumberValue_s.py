"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import *

class Test_homeAutomationDeviceNumberValue_s(unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceNumberValue

            test list:
                a dangerous number is never asked
                a falsified data can not ask a number out of the limits
                a secret number is not in the text of the class
    """

    def setUp(self):
        self.heating = HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="setpoint", homeAutomationDeviceNumberValueMinimum=5, homeAutomationDeviceNumberValueMaximum=30, homeAutomationDeviceValueRequested=21, homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_security_dangerous_number(self):
        for value in (31, 4.9, 10 ** 400, float("inf"), float("nan"), "20", True, None):
            assert self.heating.request_value(value) == False
            assert self.heating.homeAutomationDeviceValueRequested == 21

    def test_security_falsified_data(self):
        data = self.heating.to_dict()

        for badData in ({"homeAutomationDeviceValueRequested": 90}, {"homeAutomationDeviceNumberValueMaximum": 20}, {"homeAutomationDeviceNumberValueMinimum": "0"}, {"homeAutomationDeviceNumberValueUnit": "a\nb"}):
            assert self.heating.from_dict(data | badData) == False
            assert self.heating.to_dict() == data
            with self.assertRaises(TypeError):
                HomeAutomationDeviceNumberValue.__init_from_dict__(data | badData)

    def test_security_secret_number(self):
        code = HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="code", homeAutomationDeviceValueConfirmed=482159, homeAutomationDeviceValueIsSecret=True)
        assert "482159" not in str(code)
