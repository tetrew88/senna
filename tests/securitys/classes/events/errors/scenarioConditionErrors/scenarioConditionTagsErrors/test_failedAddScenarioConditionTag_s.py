"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.failedAddScenarioConditionTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddScenarioConditionTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddScenarioConditionTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddScenarioConditionTag
    target = ScenarioConditionTarget()
