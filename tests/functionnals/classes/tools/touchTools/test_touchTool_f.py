"""extra import"""
import unittest

"""core imports"""
from classes.tools.touchTools.touchTool import *
from tests.commons.commonToolTests_f import *

class Test_touchTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the TouchTool

            heritage:
                CommonToolTests_f

            test scenarios (in addition to the inherited scenarios):
                1. The user searches the button touched on a page
                2. The user goes from page to page with the finger
    """

    coreClass = TouchTool

    def setUp(self):
        self.baseData = {"id": 5, "toolId": 12, "toolConfig": {"screen": "kitchen"}, "readOnly": False, "tags": ["touch"], "priority": 1}

    def test_scenario_touched_button(self):
        buttons = {"light": (10, 10, 100, 50), "music": (120, 10, 100, 50)}
        touchedButtons = []

        for startPoint, endPoint in [((50, 30), (52, 31)), ((130, 20), (130, 20)), ((115, 20), (115, 20))]:
            if TouchTool.get_gesture(startPoint, endPoint, 0.1) == TOUCH_TAP:
                touchedButtons.append([name for name, area in buttons.items() if TouchTool.is_point_in_area(endPoint, area)])

        assert touchedButtons == [["light"], ["music"], []]

    def test_scenario_change_of_page(self):
        pages = ["home", "applications", "settings"]
        number = 0

        for startPoint, endPoint, awaitedPage in [((300, 50), (100, 60), "applications"), ((300, 50), (100, 60), "settings"), ((100, 50), (300, 60), "applications"), ((100, 50), (102, 300), "applications")]:
            gesture = TouchTool.get_gesture(startPoint, endPoint, 0.2)

            if gesture == TOUCH_SWIPES["left"]:
                number += 1
            elif gesture == TOUCH_SWIPES["right"]:
                number -= 1

            assert pages[number] == awaitedPage
