"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedUpdateScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioCondition
    target = ScenarioConditionTarget()
