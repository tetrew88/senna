"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.curve import *
from tests.commons.commonElementTests_f import *
from tests.commons.testHelpers.testMeasureHistories import create_points

class Test_curve_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the Curve

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                touch
    """

    coreClass = Curve
    values = {"curvePoints": create_points(20, 22, 21, pointDuration=600, startTime=1800000000), "curveStart": 1799999000, "curveEnd": 1800002000.5, "curvePointDuration": 600, "curveUnit": "°C", "curveColor": "secondAccent"}

    def test_scenario_touch(self):
        received = []
        points = self.instance.curvePoints
        self.instance.set_change_method(received.append)
        self.instance.update({"curveStart": 0, "curveEnd": 0})
        window = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(window)
        self.instance.create_widget(window)
        QtTool.refresh_application()
        left, top, width, height = self.instance.get_part("curve").elementArea

        # a finger which moves on the curve, even out of it
        self.instance.receive_gesture(TOUCH_PRESS, (left + 1, 50))
        assert received == []
        self.instance.receive_gesture(TOUCH_DRAG, (left + 3, 50))
        self.instance.receive_gesture(TOUCH_DRAG, (left + width / 2, 90))
        self.instance.receive_gesture(TOUCH_DRAG, (900, 50))
        self.instance.receive_gesture(TOUCH_RELEASE, (900, 50))
        assert received == [point["time"] for point in points]

        # vertical movement: the finger scrolls the window, the chosen point stays
        self.instance.receive_gesture(TOUCH_PRESS, (left + 1, 50))
        self.instance.receive_gesture(TOUCH_DRAG, (left + 3, 80))
        self.instance.receive_gesture(TOUCH_DRAG, (left, 80))
        self.instance.receive_gesture(TOUCH_RELEASE, (left, 80))
        assert self.instance.get_chosen_point() == points[2]
        self.instance.receive_gesture(TOUCH_TAP, (left, 80))
        assert self.instance.get_chosen_point() == points[0]
        QtTool.close_widget(window)
