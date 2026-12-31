"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedLockScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockScenarioCondition
    target = ScenarioConditionTarget()
