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
        self.instance.receive_gesture(TOUCH_PRESS, (100, 50))
        assert self.instance.sliderValue == 30
        self.instance.receive_gesture(TOUCH_DRAG, (100, 50))
        self.instance.receive_gesture(TOUCH_DRAG, (900, 50))
        self.instance.receive_gesture(TOUCH_DRAG, (-900, 50))
        assert received == [30, 50, 10]
        QtTool.close_widget(window)
