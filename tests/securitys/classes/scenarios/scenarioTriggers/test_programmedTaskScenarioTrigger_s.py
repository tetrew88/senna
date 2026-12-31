"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_programmedTaskScenarioTrigger_s(ScenariosTests, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskScenarioTrigger

            test list:
                1. a saved name changed by hand is refused
    """

    def test_security_changed_name(self):
        record = ScenarioTool.get_trigger_record(ScenarioTool.create_programmed_task_trigger("every morning"))
        record["triggerClassesNames"] = ["ProgrammedTaskScenarioTrigger"]

        for name in ("a\nb", 5, None, "a" * 1000):
            record["triggerData"]["programmedTaskScenarioTriggerTaskName"] = name
            assert ScenarioTool.build_trigger(record) is None