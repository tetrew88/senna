"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedChangeScenarioConditionState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeScenarioConditionState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeScenarioConditionState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeScenarioConditionState
    target = ScenarioConditionTarget()
