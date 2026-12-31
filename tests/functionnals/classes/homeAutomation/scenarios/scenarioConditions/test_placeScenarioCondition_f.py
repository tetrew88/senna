"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.testHelpers.testPlaces import *

class Test_placeScenarioCondition_f(PlacesTests, unittest.TestCase):
    """
        functional testing class of the PlaceScenarioCondition

            test list:
                1. the value of the place is calculated now from all its sensors
    """

    def test_functional_values(self):
        manager = self.create_device_manager()
        programManagers = {HOME_AUTOMATION_DEVICE_MANAGER: manager}
        first = self.create_measure_sensor("temperature", 18)
        for sensor in (first, self.create_measure_sensor("temperature", 19), self.create_binary_sensor("window", False)):
            assert manager.add_device(sensor) == True

        # mean of the two sensors: 18.5
        for values, answer in [((KITCHEN, "temperature", "lower", 19), True), ((KITCHEN, "temperature", "lower", 18.2), False), ((GARDEN, "temperature", "lower", 19), False),
                               ((KITCHEN, "humidity", "lower", 90), False), ((KITCHEN, "window", "equal", False), True), ((KITCHEN, "window", "equal", True), False), (("", "temperature", "lower", 90), False)]:
            assert DeviceScenarioTool.create_place_condition(*values).is_fulfilled(None, programManagers) == answer, values

        assert manager.confirm_value(first.uuid, "measure", 25) == True
        assert DeviceScenarioTool.create_place_condition(KITCHEN, "temperature", "lower", 19).is_fulfilled(None, programManagers) == False