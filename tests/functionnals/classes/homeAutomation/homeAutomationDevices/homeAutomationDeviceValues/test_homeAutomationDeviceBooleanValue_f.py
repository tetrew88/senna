"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import *

class Test_homeAutomationDeviceBooleanValue_f(unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceBooleanValue

            test scenarios:
                1. A lamp is turned on, then turned off with its push button
                2. Two quick presses bring back the lamp to its first state
    """

    def setUp(self):
        self.switch = HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="switch", homeAutomationDeviceValueConfirmed=False, homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_functional_lamp(self):
        assert self.switch.request_on() == True
        assert self.switch.is_on() == False
        self.switch.confirm_value(True)
        assert (self.switch.is_on(), self.switch.is_waiting()) == (True, False)

        # turned off on the wall: nothing was asked
        self.switch.confirm_value(False)
        assert (self.switch.is_on(), self.switch.is_waiting()) == (False, False)

    def test_functional_two_quick_presses(self):
        self.switch.request_toggle()
        self.switch.request_toggle()
        assert self.switch.homeAutomationDeviceValueRequested == False
        self.switch.confirm_value(False)
        assert self.switch.is_waiting() == False
