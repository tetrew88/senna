"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.failedAddScenarioConditionTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddScenarioConditionTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddScenarioConditionTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddScenarioConditionTag
    target = ScenarioConditionTarget()
