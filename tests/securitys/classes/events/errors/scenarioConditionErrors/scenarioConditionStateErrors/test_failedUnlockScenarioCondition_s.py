"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedUnlockScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockScenarioCondition
    target = ScenarioConditionTarget()
