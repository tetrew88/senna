"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.failedCheckScenarioTriggerEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioTriggerEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioTriggerEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioTriggerEquality
    target = ScenarioTriggerTarget()
