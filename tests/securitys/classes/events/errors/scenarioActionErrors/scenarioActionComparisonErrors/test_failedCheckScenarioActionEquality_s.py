"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionComparisonErrors.failedCheckScenarioActionEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioActionEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioActionEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioActionEquality
    target = ScenarioActionTarget()
