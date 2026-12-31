"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionTagAdded
    target = ScenarioConditionTarget()
