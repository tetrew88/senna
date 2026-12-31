"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerSerializationEvents.scenarioTriggerSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerSerializationEvent
    target = ScenarioTriggerTarget()
