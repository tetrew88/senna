"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioTrigger_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the ScenarioTrigger

            test list:
                1. a trigger of a mod launches the scenario
    """

    def test_functional_mod(self):
        class LogTrigger(ScenarioTrigger):
            """
                trigger of a mod: the event contains a word
            """
            def is_triggered(self, event, deviceManager):
                return "alarm" in event.event

        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        assert scenario.add_trigger(LogTrigger(readOnly=False)) == manager.add_scenario(scenario) == True

        assert manager.treat_event(Event(event="alarm started")) == 1
        assert manager.wait_scenario(scenario.uuid) == True
        assert manager.treat_event(Event(event="other")) == 0