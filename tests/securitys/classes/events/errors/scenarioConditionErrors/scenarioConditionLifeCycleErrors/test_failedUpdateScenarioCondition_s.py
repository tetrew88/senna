"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedUpdateScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioCondition
    target = ScenarioConditionTarget()
