"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerSerializationEvents.scenarioTriggerSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerSerialized
    target = ScenarioTriggerTarget()
