"""extra import"""
import unittest

"""core imports"""
from globalValues import BUTTON_GESTURES
from globalValues import BUTTON_LONG_PRESS
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.buttonController import *
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import Sensor
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from tests.commons.commonDeviceTests_u import *

class Test_buttonController_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the ButtonController

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                gestures
                buttons keys
                choices are not shared
                state events
    """

    coreClass = ButtonController
    mothers = (Sensor,)
    valuesKeys = ["button1"]

    def test_gestures(self):
        button = self.coreClass(readOnly=False)
        assert button.get_last_gesture() is None
        for gesture in BUTTON_GESTURES:
            assert button.confirm_value("button1", gesture) == True
            assert button.get_last_gesture() == gesture
        assert button.get_last_gesture(2) is None
        # nobody can press a button from the program
        assert button.request_value("button1", BUTTON_LONG_PRESS) == False

    def test_buttons_keys(self):
        button = self.coreClass(readOnly=False)
        for key in ["buttonColor", "button", "battery"]:
            button.add_value(HomeAutomationDeviceValue(homeAutomationDeviceValueKey=key))
        assert (button.get_buttons_keys(), self.coreClass.get_button_key(3)) == (["button1"], "button3")

    def test_choices_are_not_shared(self):
        self.instance.get_value("button1").homeAutomationDeviceValueChoices.clear()
        self.instance.get_value("button1")._homeAutomationDeviceValueChoices[0]["name"] = "changed"
        assert self.coreClass.create_button_value(1).get_choices_names()[0] == "short press"

    def test_state_events(self):
        for key, isButton in [("button1", True), ("battery", False)]:
            assert self.instance.is_momentary_value(key) == isButton
            assert self.instance.get_state_events(key, None, BUTTON_LONG_PRESS) == ["buttonPressed"] * isButton
