"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedDisableScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableScenarioCondition
    target = ScenarioConditionTarget()
