"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.calendarInput import *
from tests.commons.commonElementTests_f import *

class Test_slider_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the CalendarInput

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                touch
    """

    coreClass = CalendarInput
    values = {"calendarMonth": "2027-01", "calendarMarkedDates": ["2027-01-05"]}

    def test_scenario_touch(self):
        received = []
        self.instance.set_change_method(received.append)
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        self.instance.create_widget(window)
        self.instance.place_parts(700, 800)
        self.instance.receive_gesture(TOUCH_TAP, (650, 50))
        self.instance.receive_gesture(TOUCH_TAP, (50, 250))
        # february 2027 begins a monday
        assert received == ["2027-02-01"]
        QtTool.close_widget(window)
