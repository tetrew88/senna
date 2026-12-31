"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.failedUpdateScenarioConditionTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioConditionTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioConditionTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioConditionTags
    target = ScenarioConditionTarget()
