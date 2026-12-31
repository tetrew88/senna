"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.failedRemoveScenarioConditionTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveScenarioConditionTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveScenarioConditionTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveScenarioConditionTag
    target = ScenarioConditionTarget()
