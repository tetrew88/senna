"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.failedCheckScenarioActionDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioActionDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioActionDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioActionDiff
    target = ScenarioActionTarget()
