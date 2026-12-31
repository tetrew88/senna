"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionStateErrors.failedChangeScenarioConditionPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeScenarioConditionPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeScenarioConditionPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeScenarioConditionPriority
    target = ScenarioConditionTarget()
