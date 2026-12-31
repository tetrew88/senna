"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedUnlockScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockScenarioCondition
    target = ScenarioConditionTarget()
