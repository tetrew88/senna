"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_timeScenarioCondition_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the TimeScenarioCondition

            test list:
                1. a scenario is only launched at the accepted hours
    """

    def test_functional_hours(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        condition = ScenarioTool.create_time_condition("00:00", "00:00", [], "never")
        assert scenario.add_trigger(EventTrigger(readOnly=False)) == scenario.add_condition(condition) == manager.add_scenario(scenario) == True

        assert manager.treat_event(Event()) == 0
        assert manager.update_condition(scenario.uuid, condition.uuid, {"timeScenarioConditionDays": [0, 1, 2, 3, 4, 5, 6]}) == True
        assert manager.treat_event(Event()) == 1
        assert manager.wait_scenario(scenario.uuid) == True