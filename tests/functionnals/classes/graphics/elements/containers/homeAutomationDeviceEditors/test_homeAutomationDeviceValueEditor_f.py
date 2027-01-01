"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.homeAutomationDeviceEditors.homeAutomationDeviceValueEditor import *
from tests.commons.testHelpers.testDeviceEditors import *
from tests.commons.commonElementTests_f import *

class Test_homeAutomationDeviceValueEditor_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueEditor

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                one order at the end of the movement
                the device answers during the movement
                element chosen by a mod
    """

    coreClass = HomeAutomationDeviceValueEditor

    def show(self, value):
        """
            method used for show a value in a window, the requests are noted in the value as a manager does it
        """
        self.requests = []
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        self.instance.elementArea = [0, 0, 400, 260]
        self.instance.set_request_method(lambda key, content: self.requests.append(content) or value.request_value(content))
        self.instance.create_widget(window)
        self.instance.show_value(value)

        return window

    def test_scenario_one_order(self):
        value = create_number("brightness", 50, 0, 100, "%")
        window = self.show(value)
        slider = self.instance.get_control()
        width, height = QtTool.get_widget_size(slider.get_widget())
        QTest.mousePress(slider.get_widget(), Qt.MouseButton.LeftButton, pos=QPoint(round(width / 2), round(height / 2)))

        for distance in range(10, 100, 10):
            QTest.mouseMove(slider.get_widget(), QPoint(round(width / 2) + distance, round(height / 2)))

        assert (self.requests, self.instance.is_touched()) == ([], True)
        assert self.instance.get_own_element("state").displayText != "50 %"
        QTest.mouseRelease(slider.get_widget(), Qt.MouseButton.LeftButton, pos=QPoint(round(width / 2) + 90, round(height / 2)))
        assert (len(self.requests), self.instance.is_touched()) == (1, False)
        assert value.is_waiting() == True
        assert "demand\u00e9" in self.instance.get_own_element("state").displayText

        # one touch on a switch is one order too
        value = create_value(HomeAutomationDeviceBooleanValue, "on", False)
        self.instance.set_request_method(lambda key, content: self.requests.append(content) or value.request_value(content))
        self.instance.show_value(value)
        self.requests.clear()
        QTest.mouseClick(self.instance.get_control().get_widget(), Qt.MouseButton.LeftButton)
        assert self.requests == [True]
        assert self.instance.get_control().switchIsOn == True
        QtTool.close_widget(window)

    def test_scenario_answer_during_movement(self):
        value = create_value(HomeAutomationDeviceColorValue, "color", "#ff0000")
        window = self.show(value)
        picker = self.instance.get_control()
        picker.receive_gesture(TOUCH_PRESS, (100, 50))
        chosenColor = picker.pickerColor

        # the circle stays under the finger
        value.confirm_value("#00ff00")
        self.instance.show_value(value)
        assert picker.pickerColor == chosenColor

        # the finger leaves: the color is asked, then confirmed by the lamp
        picker.receive_gesture(TOUCH_RELEASE, (100, 50))
        assert self.requests == [chosenColor]
        value.confirm_value(chosenColor)
        value.confirm_value("#0000ff")
        self.instance.show_value(value)
        assert picker.pickerColor == "#0000ff"

        # a finger which touches nothing new sends nothing
        picker.receive_gesture(TOUCH_RELEASE, (100, 50))
        assert len(self.requests) == 1
        QtTool.close_widget(window)

    def test_scenario_mod(self):
        class EasyEditor(HomeAutomationDeviceValueEditor):
            def get_control_name(self, value):
                return "Slider" if value.homeAutomationDeviceValueKey == "brightness" else "Button"

        editor = EasyEditor(elementName="easy", readOnly=False)
        editor.show_value(create_number("brightness", 5, 0, 5000))
        assert type(editor.get_control()) is Slider
        editor.show_value(create_value(HomeAutomationDeviceBooleanValue, "on"))
        assert type(editor.get_control()).__name__ == "Button"
