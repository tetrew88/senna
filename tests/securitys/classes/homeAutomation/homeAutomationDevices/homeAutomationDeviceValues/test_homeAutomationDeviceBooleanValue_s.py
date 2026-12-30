"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import *

class Test_homeAutomationDeviceBooleanValue_s(unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceBooleanValue

            test list:
                a falsified data can not replace a bool
                a value which can not be changed is never asked
    """

    def test_security_falsified_data(self):
        lock = HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="lock", homeAutomationDeviceValueConfirmed=True, homeAutomationDeviceValueIsWritable=True, readOnly=False)
        data = lock.to_dict()

        for value in (0, 1, "False", []):
            for name in ("homeAutomationDeviceValueConfirmed", "homeAutomationDeviceValueRequested"):
                assert lock.from_dict(data | {name: value}) == False
                with self.assertRaises(TypeError):
                    HomeAutomationDeviceBooleanValue.__init_from_dict__(data | {name: value})
        assert lock.to_dict() == data

    def test_security_value_not_writable(self):
        smoke = HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="smoke", homeAutomationDeviceValueConfirmed=True, readOnly=False)

        assert (smoke.request_on(), smoke.request_off(), smoke.request_toggle()) == (False, False, False)
        with self.assertRaises(TypeError):
            smoke.homeAutomationDeviceValueRequested = False
        assert smoke.is_on() == True
