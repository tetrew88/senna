"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import *

class Test_homeAutomationDeviceValue_s(unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValue

            test list:
                a secret value is never in a text of the class nor in an error
                a text can not write a false line in a log
                a very long text is refused
                a falsified data can not ask a forbidden value
                a falsified data does not change the class
    """

    def setUp(self):
        self.code = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="code", homeAutomationDeviceValueConfirmed="4821", homeAutomationDeviceValueRequested="7359", homeAutomationDeviceValueIsWritable=True, homeAutomationDeviceValueIsSecret=True, readOnly=False)

    def test_security_secret_value(self):
        for text in (str(self.code), repr(self.code)):
            assert "4821" not in text
            assert "7359" not in text

        with self.assertRaises(TypeError) as context:
            self.code.homeAutomationDeviceValueRequested = ["7359"]
        assert "7359" not in str(context.exception)

    def test_security_text_on_several_lines(self):
        self.code.homeAutomationDeviceValueIsSecret = False
        self.code.confirm_value("a\nERROR false line\x1b[31m")
        assert "\nERROR" not in str(self.code)
        assert "\x1b" not in str(self.code)

        for name in ("a\nERROR false line", "a\x1b[31m", "a\u2028b"):
            with self.assertRaises(TypeError):
                self.code.homeAutomationDeviceValueName = name
            with self.assertRaises(TypeError):
                self.code.homeAutomationDeviceValueChoices = [{"value": 1, "name": name}]
            with self.assertRaises(TypeError):
                HomeAutomationDeviceValue(homeAutomationDeviceValueKey=name)

    def test_security_very_long_text(self):
        assert self.code.request_value("a" * 1000000) == False
        assert self.code.confirm_value("a" * 1000000) == False
        assert self.code.homeAutomationDeviceValueConfirmed == "4821"

    def test_security_forbidden_request(self):
        data = self.code.to_dict()

        for badData in ({"homeAutomationDeviceValueIsWritable": False}, {"homeAutomationDeviceValueChoices": [{"value": 1, "name": "one"}]}):
            with self.assertRaises(TypeError):
                HomeAutomationDeviceValue.__init_from_dict__(data | badData)
            assert self.code.from_dict(data | badData) == False
            assert self.code.to_dict() == data

    def test_security_falsified_data(self):
        data = self.code.to_dict()

        for badData in ({"homeAutomationDeviceValueKey": 1}, {"homeAutomationDeviceValueConfirmed": {"a": 1}}, {"homeAutomationDeviceValueIsSecret": 0}, {"homeAutomationDeviceValueIsWritable": 1}):
            assert self.code.from_dict(data | {"homeAutomationDeviceValueName": "changed"} | badData) == False
            assert self.code.to_dict() == data
