"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.failedCheckScenarioConditionEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioConditionEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioConditionEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioConditionEquality
    target = ScenarioConditionTarget()
