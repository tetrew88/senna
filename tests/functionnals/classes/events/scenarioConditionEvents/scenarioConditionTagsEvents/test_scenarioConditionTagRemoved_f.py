"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionTagRemoved
    target = ScenarioConditionTarget()
