"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionEvent
    target = ScenarioConditionTarget()
