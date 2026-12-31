"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionSerializationEvents.scenarioActionSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionSerializationEvent
    target = ScenarioActionTarget()
