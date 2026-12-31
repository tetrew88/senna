"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionTagsEvent
    target = ScenarioConditionTarget()
