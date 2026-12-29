"""extra import"""
import unittest

"""core imports"""
from classes.tools.touchTools.touchTool import *
from tests.commons.commonToolTests_s import *

class Test_touchTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the TouchTool

            heritage:
                CommonToolTests_s

            test scenarios (in addition to the inherited scenarios):
                1. Never an exception with bad values
    """

    coreClass = TouchTool

    def setUp(self):
        self.lockedTool = TouchTool(id=1, toolConfig={"safeMode": True}, readOnly=True)

    def test_security_bad_values_never_raise(self):
        for badValue in (None, "", "bad", 5, True, b"ab", [], {}, [[], []], (None, None), ("a", "b"), (float("nan"), float("inf")), (10 ** 400, 0), {1: 2, 3: 4}):
            assert TouchTool.get_distance(badValue, (0, 0)) == -1.0
            assert TouchTool.get_direction((0, 0), badValue) == ""
            assert TouchTool.get_gesture(badValue, badValue, 0.1) == ""
            assert TouchTool.is_movement(badValue, badValue) == False
            assert TouchTool.is_swipe(badValue, badValue, 0.1) == False
            assert TouchTool.is_point_in_area(badValue, (0, 0, 10, 10)) == False
            assert TouchTool.is_point_in_area((0, 0), badValue) == False

        for badDuration in (None, "1", True, [], -1, float("nan")):
            assert TouchTool.get_gesture((0, 0), (0, 0), badDuration) == ""
            assert TouchTool.is_swipe((0, 0), (100, 0), badDuration) == False
