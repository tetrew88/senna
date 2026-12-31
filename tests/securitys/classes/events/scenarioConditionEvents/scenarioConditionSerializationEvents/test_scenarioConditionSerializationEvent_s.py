"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionSerializationEvents.scenarioConditionSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionSerializationEvent
    target = ScenarioConditionTarget()
