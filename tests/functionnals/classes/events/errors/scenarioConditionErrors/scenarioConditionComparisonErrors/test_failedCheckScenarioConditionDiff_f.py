"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionComparisonErrors.failedCheckScenarioConditionDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioConditionDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioConditionDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioConditionDiff
    target = ScenarioConditionTarget()
