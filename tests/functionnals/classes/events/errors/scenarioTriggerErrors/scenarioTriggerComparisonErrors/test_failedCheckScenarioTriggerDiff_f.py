"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.failedCheckScenarioTriggerDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioTriggerDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioTriggerDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioTriggerDiff
    target = ScenarioTriggerTarget()
