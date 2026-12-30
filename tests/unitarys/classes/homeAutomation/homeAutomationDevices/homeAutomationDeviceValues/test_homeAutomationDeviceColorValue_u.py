"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceColorValue import *
from tests.commons.commonClassTests_u import *

class Test_homeAutomationDeviceColorValue_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceColorValue

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                type of the value
                comparison of two colors
                conversions
                request and confirmation
                get methods
                choices
    """

    coreClass = HomeAutomationDeviceColorValue

    def setUp(self):
        self.instance = HomeAutomationDeviceColorValue(homeAutomationDeviceValueKey="color", homeAutomationDeviceValueConfirmed="#FF8800", homeAutomationDeviceValueRequested="#0000ff", homeAutomationDeviceValueIsWritable=True, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.instance, HomeAutomationDeviceValue)
        assert self.instance.classType == "HomeAutomationDeviceColorValue"
        assert self.instance.isConform == True

    def test_type_of_the_value(self):
        for value in ("#000000", "#ffffff", "#Ff8800"):
            assert HomeAutomationDeviceColorValue.check_value_type_conformity(value) == True
        for value in ("", "red", "ff8800", "#ff880", "#ff88000", "#gg8800", "#ff8800\n", " #ff8800", "#fff", 0, None, True):
            assert HomeAutomationDeviceColorValue.check_value_type_conformity(value) == False
            assert self.instance.request_value(value) == False
            assert self.instance.confirm_value(value) == False

        with self.assertRaises(TypeError):
            HomeAutomationDeviceColorValue(homeAutomationDeviceValueConfirmed="red")

    def test_comparison_of_two_colors(self):
        for first, second, result in (("#ff8800", "#FF8800", True), ("#ff8800", "#ff8801", False), ("#ff8800", None, False), (None, "#ff8800", False)):
            assert HomeAutomationDeviceColorValue.compare_values(first, second) == result

    def test_conversions(self):
        for color, text in (((255, 136, 0), "#ff8800"), ((0, 0, 0), "#000000"), ((1, 2, 255), "#0102ff")):
            assert HomeAutomationDeviceColorValue.get_text_from_color(*color) == text
            assert HomeAutomationDeviceColorValue.get_color_from_text(text) == dict(zip(("red", "green", "blue"), color))

        for color in ((256, 0, 0), (0, -1, 0), (0, 0, 1.5), (True, 0, 0), ("1", 0, 0)):
            assert HomeAutomationDeviceColorValue.get_text_from_color(*color) == ""
        for text in ("red", "", None, 1):
            assert HomeAutomationDeviceColorValue.get_color_from_text(text) == {}

    def test_request_and_confirmation(self):
        assert self.instance.request_color(255, 0, 170) == True
        assert self.instance.homeAutomationDeviceValueRequested == "#ff00aa"
        assert self.instance.request_color(256, 0, 0) == False

        # the device answers with capital letters: it is the same color
        assert self.instance.confirm_value("#FF00AA") == True
        assert self.instance.is_waiting() == False
        self.instance.lock()
        assert self.instance.request_color(0, 0, 0) == False

    def test_get_methods(self):
        assert self.instance.get_confirmed_color() == {"red": 255, "green": 136, "blue": 0}
        assert self.instance.get_requested_color() == {"red": 0, "green": 0, "blue": 255}
        value = HomeAutomationDeviceColorValue()
        assert (value.get_confirmed_color(), value.get_requested_color()) == ({}, {})

    def test_choices(self):
        self.instance.homeAutomationDeviceValueChoices = [{"value": "#ff0000", "name": "red"}]
        assert self.instance.is_waiting() == False
        assert self.instance.request_value("#FF0000") == True
        assert self.instance.get_choice_name("#FF0000") == "red"
        assert self.instance.request_value("#00ff00") == False
