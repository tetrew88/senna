"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.failedCheckScenarioTriggerDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioTriggerDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioTriggerDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioTriggerDiff
    target = ScenarioTriggerTarget()
