"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.scenarioConditionTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionTagsError
    target = ScenarioConditionTarget()
