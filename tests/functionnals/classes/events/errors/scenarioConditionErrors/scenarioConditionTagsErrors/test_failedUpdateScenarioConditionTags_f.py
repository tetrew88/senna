"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.failedUpdateScenarioConditionTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioConditionTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioConditionTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioConditionTags
    target = ScenarioConditionTarget()
