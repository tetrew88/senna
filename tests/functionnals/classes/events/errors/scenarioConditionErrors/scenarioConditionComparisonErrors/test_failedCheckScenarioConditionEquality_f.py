"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.failedCheckScenarioConditionEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioConditionEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioConditionEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioConditionEquality
    target = ScenarioConditionTarget()
