"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedResetScenarioConditionTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetScenarioConditionTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetScenarioConditionTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetScenarioConditionTimeToLive
    target = ScenarioConditionTarget()
