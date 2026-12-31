"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testScenarios import *

class Test_timeScenarioCondition_s(ScenariosTests, unittest.TestCase):
    """
        security testing class of the TimeScenarioCondition

            test list:
                1. a saved hour or day changed by hand is refused
    """

    def test_security_changed_hours(self):
        for key, values in [("timeScenarioConditionStartHour", ["25:00", "12:00\n", "\u0661\u0662:00", None]), ("timeScenarioConditionDays", [[8], [0, 0], "0", {}])]:
            for value in values:
                record = ScenarioTool.get_condition_record(ScenarioTool.create_time_condition("22:00", "06:00"))
                record["conditionClassesNames"] = ["TimeScenarioCondition"]
                record["conditionData"][key] = value
                assert ScenarioTool.build_condition(record) is None, value