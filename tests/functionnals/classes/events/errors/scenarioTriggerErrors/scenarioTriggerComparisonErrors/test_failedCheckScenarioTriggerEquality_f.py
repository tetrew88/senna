"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerComparisonErrors.failedCheckScenarioTriggerEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioTriggerEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioTriggerEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioTriggerEquality
    target = ScenarioTriggerTarget()
