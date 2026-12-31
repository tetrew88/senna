"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionOperationErrors.failedCheckScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioCondition
    target = ScenarioConditionTarget()
