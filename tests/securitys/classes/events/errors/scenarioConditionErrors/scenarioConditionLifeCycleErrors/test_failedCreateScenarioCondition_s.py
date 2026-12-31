"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedCreateScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateScenarioCondition
    target = ScenarioConditionTarget()
