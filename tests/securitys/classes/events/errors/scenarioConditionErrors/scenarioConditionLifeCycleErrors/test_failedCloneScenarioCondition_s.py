"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedCloneScenarioCondition import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneScenarioCondition_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneScenarioCondition

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneScenarioCondition
    target = ScenarioConditionTarget()
