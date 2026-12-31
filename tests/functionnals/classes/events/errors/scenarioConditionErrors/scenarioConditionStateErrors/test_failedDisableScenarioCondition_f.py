"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedDisableScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableScenarioCondition
    target = ScenarioConditionTarget()
