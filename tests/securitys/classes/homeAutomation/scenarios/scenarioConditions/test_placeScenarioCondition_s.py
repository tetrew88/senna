"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.testHelpers.testPlaces import *

class Test_placeScenarioCondition_s(PlacesTests, unittest.TestCase):
    """
        security testing class of the PlaceScenarioCondition

            test list:
                1. a place whose sensors do not answer refuses the launch
    """

    def test_security_unknown_value(self):
        manager = self.create_device_manager()
        window = self.create_binary_sensor("window", False)
        assert manager.add_device(window) == True
        condition = DeviceScenarioTool.create_place_condition(KITCHEN, "window", "equal", False)
        assert condition.is_fulfilled(None, {HOME_AUTOMATION_DEVICE_MANAGER: manager}) == True
        assert manager.set_device_unreachable(window.uuid) == True
        assert condition.is_fulfilled(None, {HOME_AUTOMATION_DEVICE_MANAGER: manager}) == False