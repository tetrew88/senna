"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedActivateScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateScenarioCondition
    target = ScenarioConditionTarget()
