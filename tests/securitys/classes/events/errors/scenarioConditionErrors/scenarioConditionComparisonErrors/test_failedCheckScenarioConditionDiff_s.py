"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.failedCheckScenarioConditionDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioConditionDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioConditionDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioConditionDiff
    target = ScenarioConditionTarget()
