"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioSerializationEvents.scenarioSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioSerializationEvent
    target = ScenarioTarget()
