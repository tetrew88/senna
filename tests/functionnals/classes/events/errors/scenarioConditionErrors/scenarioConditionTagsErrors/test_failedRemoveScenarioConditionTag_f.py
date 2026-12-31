"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.failedRemoveScenarioConditionTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveScenarioConditionTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveScenarioConditionTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveScenarioConditionTag
    target = ScenarioConditionTarget()
