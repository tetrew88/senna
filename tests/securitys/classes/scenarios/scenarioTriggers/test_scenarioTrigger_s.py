"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioTrigger_s(ScenariosTests, unittest.TestCase):
    """
        security testing class of the ScenarioTrigger

            test list:
                1. the trigger of a disabled mod is kept, and never launches the scenario
    """

    def test_security_unknown_class(self):
        record = ScenarioTool.get_trigger_record(ScenarioTrigger(scenarioTriggerName="mod", readOnly=False))
        record["triggerClassesNames"] = ["TriggerOfMod", "ScenarioTrigger"]
        record["triggerData"]["informationOfMod"] = 5
        trigger = ScenarioTool.build_trigger(record)

        assert type(trigger) is ScenarioTrigger
        assert trigger.is_triggered(Event(), self.programManagers) == False
        # saved again, nothing of the mod is lost
        assert ScenarioTool.get_trigger_record(trigger, record) == record