"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionLifeCycleErrors.failedUpdateScenarioConditionTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioConditionTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioConditionTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioConditionTimeToLive
    target = ScenarioConditionTarget()
