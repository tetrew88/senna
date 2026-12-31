"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedLockScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockScenarioCondition
    target = ScenarioConditionTarget()
