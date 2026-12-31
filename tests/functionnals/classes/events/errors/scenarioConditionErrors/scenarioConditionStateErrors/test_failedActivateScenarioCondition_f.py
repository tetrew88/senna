"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedActivateScenarioCondition import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateScenarioCondition_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateScenarioCondition

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateScenarioCondition
    target = ScenarioConditionTarget()
