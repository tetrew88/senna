"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedChangeScenarioConditionState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeScenarioConditionState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeScenarioConditionState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeScenarioConditionState
    target = ScenarioConditionTarget()
