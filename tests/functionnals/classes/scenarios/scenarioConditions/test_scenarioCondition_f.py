"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioCondition_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the ScenarioCondition

            test list:
                1. a condition of a mod accepts or refuses the launch
    """

    def test_functional_mod(self):
        class HolidayCondition(ScenarioCondition):
            """
                condition of a mod: the user is on holiday
            """
            isOnHoliday = False

            def is_fulfilled(self, scenario, deviceManager):
                return HolidayCondition.isOnHoliday

        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        assert scenario.add_trigger(EventTrigger(readOnly=False)) == scenario.add_condition(HolidayCondition(readOnly=False)) == manager.add_scenario(scenario) == True

        assert manager.treat_event(Event()) == 0
        HolidayCondition.isOnHoliday = True
        assert manager.treat_event(Event()) == 1
        assert manager.wait_scenario(scenario.uuid) == True