"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.curve import *
from tests.commons.commonElementTests_s import *
from tests.commons.testHelpers.testMeasureHistories import create_points

class Test_curve_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the Curve

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                points received from another program
    """

    coreClass = Curve
    values = {"curvePoints": create_points(20, 22, 21, pointDuration=600, startTime=1800000000), "curveStart": 1799999000, "curveEnd": 1800002000.5, "curvePointDuration": 600, "curveUnit": "°C", "curveColor": "secondAccent"}

    def test_strange_points(self):
        # very far times and very big or very small measures never stop the window
        for time in [-10 ** 12, 0, 10 ** 30]:
            for value in [-10 ** 300, 0, 10 ** -300, 10 ** 300]:
                points = [{"time": time, "value": value, "minimum": value, "maximum": value}]
                assert self.instance.update({"curvePoints": points, "curveStart": 0, "curveEnd": 0}) == True
                self.get_picture(self.instance)

        assert self.receivedErrors == []

    def test_measures_are_never_shown_in_the_text(self):
        assert "'value'" not in str(self.instance)
