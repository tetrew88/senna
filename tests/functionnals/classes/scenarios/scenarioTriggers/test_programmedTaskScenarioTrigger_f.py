"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskExecuted import ProgrammedTaskExecuted
from tests.commons.testHelpers.testScenarios import *

class Test_programmedTaskScenarioTrigger_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskScenarioTrigger

            test list:
                1. a programmed task launches the scenario
    """

    def test_functional_task(self):
        manager = self.create_scenario_manager()
        scenario = self.create_scenario()
        assert scenario.add_trigger(ScenarioTool.create_programmed_task_trigger("every morning")) == manager.add_scenario(scenario) == True

        assert manager.treat_event(ProgrammedTaskExecuted(targetProgrammedTaskName="every evening")) == 0
        assert manager.treat_event(ProgrammedTaskExecuted(targetProgrammedTaskName="every morning")) == 1
        assert manager.wait_scenario(scenario.uuid) == True
        assert self.lamp.get_value("brightness").homeAutomationDeviceValueRequested == 20