"""extra import"""
import unittest

"""core imports"""
from classes.tools.touchTools.touchTool import *
from tests.commons.commonClassTests_u import *

class Test_touchTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the TouchTool

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                check methods
                get_distance
                get_direction
                get_gesture
                is methods
                is_point_in_area
    """

    coreClass = TouchTool

    def setUp(self):
        self.instance = TouchTool(id=1, toolId=10, toolConfig={"timeout": 5}, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, Tool)
        assert (self.instance.classType, self.instance.className, self.instance.toolType, self.instance.toolName) == ("TouchTool", "TouchTool", "touchTool", "TouchTool")
        assert self.instance.isConform == True

    def test_creation(self):
        tool = TouchTool()
        assert tool.readOnly == True
        assert (tool.toolVersion, tool.description) == ("1.0.0", "instance of touch tool")

        with self.assertRaises(TypeError):
            TouchTool(toolName=1)

    def test_check_methods(self):
        for point in ((0, 0), [1.5, -2], (MAX_GRAPHIC_SIZE, 0)):
            assert TouchTool.check_point_conformity(point) == True, point
        for point in ((), (1,), (1, 2, 3), (True, 1), ("1", 2), (float("nan"), 1), (float("inf"), 1), (MAX_GRAPHIC_SIZE + 1, 0), "ab", None, 1):
            assert TouchTool.check_point_conformity(point) == False, point

        for duration in (0, 0.5, 10):
            assert TouchTool.check_duration_conformity(duration) == True
        for duration in (-0.1, True, "1", None, float("nan")):
            assert TouchTool.check_duration_conformity(duration) == False

        assert TouchTool.check_touch_size_conformity(MINIMUM_TOUCH_SIZE, MINIMUM_TOUCH_SIZE) == True
        assert TouchTool.check_touch_size_conformity(MINIMUM_TOUCH_SIZE - 1, 100) == False
        assert TouchTool.check_touch_size_conformity(100, MINIMUM_TOUCH_SIZE - 1) == False
        assert TouchTool.check_touch_size_conformity("100", 100) == False

    def test_get_distance(self):
        assert TouchTool.get_distance((0, 0), (3, 4)) == 5
        assert TouchTool.get_distance((2, 2), (2, 2)) == 0
        assert TouchTool.get_distance((0, 0), None) == -1.0
        assert TouchTool.get_distance(None, (0, 0)) == -1.0

    def test_get_direction(self):
        for endPoint, direction in [((50, 10), "right"), ((-50, 10), "left"), ((10, 50), "down"), ((10, -50), "up"), ((50, 50), "right")]:
            assert TouchTool.get_direction((0, 0), endPoint) == direction

        assert TouchTool.get_direction((0, 0), (3, 3)) == ""
        assert TouchTool.get_direction((0, 0), "bad") == ""

    def test_get_gesture(self):
        # (end of the movement started at (0, 0), duration, awaited gesture)
        for endPoint, duration, gesture in [((0, 0), 0.1, "tap"),
                                            ((TOUCH_MOVEMENT_DISTANCE, 0), 0.1, "tap"),
                                            ((2, 2), TOUCH_LONG_PRESS_DURATION, "longPress"),
                                            ((TOUCH_SWIPE_DISTANCE, 0), TOUCH_SWIPE_DURATION, "swipeRight"),
                                            ((-100, 0), 0.1, "swipeLeft"),
                                            ((0, 100), 0.1, "swipeDown"),
                                            ((0, -100), 0.1, "swipeUp"),
                                            ((100, 0), TOUCH_SWIPE_DURATION + 0.1, "drag"),
                                            ((TOUCH_SWIPE_DISTANCE - 1, 0), 0.1, "drag")]:
            assert TouchTool.get_gesture((0, 0), endPoint, duration) == gesture, (endPoint, duration)

        assert TouchTool.get_gesture(None, (0, 0), 0.1) == ""
        assert TouchTool.get_gesture((0, 0), (0, 0), -1) == ""

    def test_is_methods(self):
        assert TouchTool.is_movement((0, 0), (TOUCH_MOVEMENT_DISTANCE + 1, 0)) == True
        assert TouchTool.is_movement((0, 0), (TOUCH_MOVEMENT_DISTANCE, 0)) == False
        assert TouchTool.is_movement((0, 0), None) == False
        assert TouchTool.is_swipe((0, 0), (100, 0), 0.1) == True
        assert TouchTool.is_swipe((0, 0), (100, 0), None) == False

    def test_is_point_in_area(self):
        for point, isIn in [((10, 20), True), ((39.9, 59.9), True), ((40, 30), False), ((20, 60), False), ((9, 30), False), ((20, 19), False)]:
            assert TouchTool.is_point_in_area(point, (10, 20, 30, 40)) == isIn, point

        for area in ((1, 2, 3), "area", None, (0, 0, "1", 1), (None, 0, 1, 1)):
            assert TouchTool.is_point_in_area((0, 0), area) == False
