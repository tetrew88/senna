"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionAccessErrors.failedCheckScenarioConditionChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioConditionChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioConditionChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioConditionChecksum
    target = ScenarioConditionTarget()
