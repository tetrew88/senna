"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_scenarioCondition_s(ScenariosTests, unittest.TestCase):
    """
        security testing class of the ScenarioCondition

            test list:
                1. the condition of a disabled mod is kept, and refuses the launch
    """

    def test_security_unknown_class(self):
        record = ScenarioTool.get_condition_record(ScenarioCondition(scenarioConditionName="mod", readOnly=False))
        record["conditionClassesNames"] = ["ConditionOfMod", "ScenarioCondition"]
        record["conditionData"]["informationOfMod"] = 5
        condition = ScenarioTool.build_condition(record)

        assert type(condition) is ScenarioCondition
        assert condition.is_fulfilled(None, self.programManagers) == False
        # saved again, nothing of the mod is lost
        assert ScenarioTool.get_condition_record(condition, record) == record