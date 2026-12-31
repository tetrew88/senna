"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedResetScenarioConditionTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetScenarioConditionTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetScenarioConditionTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetScenarioConditionTimeToLive
    target = ScenarioConditionTarget()
