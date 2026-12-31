"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.failedCheckScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioCondition
    target = ScenarioConditionTarget()
