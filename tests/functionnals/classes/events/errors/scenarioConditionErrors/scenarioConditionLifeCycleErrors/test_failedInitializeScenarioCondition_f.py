"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedInitializeScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeScenarioCondition
    target = ScenarioConditionTarget()
