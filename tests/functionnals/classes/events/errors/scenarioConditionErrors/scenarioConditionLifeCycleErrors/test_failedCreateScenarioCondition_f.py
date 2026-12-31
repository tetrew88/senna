"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedCreateScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateScenarioCondition
    target = ScenarioConditionTarget()
