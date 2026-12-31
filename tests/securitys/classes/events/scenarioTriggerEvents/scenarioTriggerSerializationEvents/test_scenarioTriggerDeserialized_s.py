"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerSerializationEvents.scenarioTriggerDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerDeserialized
    target = ScenarioTriggerTarget()
