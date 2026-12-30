"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import *

class Test_homeAutomationDeviceNumberValue_f(unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceNumberValue

            test scenarios:
                1. The brightness of a lamp changes slowly until the value asked
                2. A number written with a decimal by the device confirms the request
                3. A setting of a device proposes names for some of its numbers
    """

    def test_functional_brightness(self):
        brightness = HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="brightness", homeAutomationDeviceNumberValueUnit="%", homeAutomationDeviceNumberValueMinimum=0, homeAutomationDeviceNumberValueMaximum=99, homeAutomationDeviceValueIsWritable=True, readOnly=False)
        assert brightness.request_value(150) == False
        assert brightness.request_value(50) == True

        for step in (10, 30):
            brightness.confirm_value(step)
            assert (brightness.homeAutomationDeviceValueConfirmed, brightness.is_waiting()) == (step, True)
        brightness.confirm_value(50)
        assert (brightness.homeAutomationDeviceValueConfirmed, brightness.is_waiting()) == (50, False)

    def test_functional_decimal_number(self):
        temperature = HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="setpoint", homeAutomationDeviceNumberValueUnit="°C", homeAutomationDeviceValueIsWritable=True, readOnly=False)
        temperature.request_value(20)
        temperature.confirm_value(20.0)
        assert temperature.is_waiting() == False

    def test_functional_setting_with_choices(self):
        led = HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="led", homeAutomationDeviceValueChoices=[{"value": 0, "name": "off"}, {"value": 1, "name": "blinking"}], homeAutomationDeviceValueIsWritable=True, homeAutomationDeviceValueIsAdvanced=True, readOnly=False)
        assert led.request_value(2) == False
        assert led.request_value(1) == True
        assert led.get_choice_name(led.homeAutomationDeviceValueRequested) == "blinking"
