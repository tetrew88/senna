"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioComparisonErrors.failedCheckScenarioEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioEquality
    target = ScenarioTarget()
