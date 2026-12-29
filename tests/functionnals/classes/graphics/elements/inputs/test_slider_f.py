"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.slider import *
from tests.commons.commonElementTests_f import *

class Test_slider_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the Slider

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                touch
    """

    coreClass = Slider
    values = {"sliderValue": 20, "sliderMinimum": 10, "sliderMaximum": 50}

    def test_scenario_touch(self):
        received = []
        self.instance.set_change_method(received.append)
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        widget = self.instance.create_widget(window)
        self.instance.receive_gesture(TOUCH_PRESS, (90, 50))
        assert received == []
        self.instance.receive_gesture(TOUCH_DRAG, (100, 50))
        self.instance.receive_gesture(TOUCH_DRAG, (900, 90))
        self.instance.receive_gesture(TOUCH_DRAG, (-900, 50))
        self.instance.receive_gesture(TOUCH_RELEASE, (-900, 50))
        assert received == [30, 50, 10]

        # vertical movement: the finger scrolls the window, the value stays
        self.instance.receive_gesture(TOUCH_PRESS, (100, 50))
        self.instance.receive_gesture(TOUCH_DRAG, (105, 80))
        self.instance.receive_gesture(TOUCH_DRAG, (190, 80))
        self.instance.receive_gesture(TOUCH_RELEASE, (190, 80))
        assert received == [30, 50, 10]
        QTest.mouseClick(widget, Qt.MouseButton.LeftButton)
        assert received[:3] == [30, 50, 10]
        assert round(received[3]) == 30
        QtTool.close_widget(window)
