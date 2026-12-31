"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedUpdateScenarioConditionTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioConditionTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioConditionTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioConditionTimeToLive
    target = ScenarioConditionTarget()
