"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedCloneScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneScenarioCondition
    target = ScenarioConditionTarget()
