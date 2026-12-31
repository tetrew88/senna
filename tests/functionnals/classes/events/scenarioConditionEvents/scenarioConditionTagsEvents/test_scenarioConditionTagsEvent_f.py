"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionTagsEvent
    target = ScenarioConditionTarget()
