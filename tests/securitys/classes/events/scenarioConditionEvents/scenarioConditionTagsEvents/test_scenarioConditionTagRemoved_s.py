"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionTagRemoved
    target = ScenarioConditionTarget()
