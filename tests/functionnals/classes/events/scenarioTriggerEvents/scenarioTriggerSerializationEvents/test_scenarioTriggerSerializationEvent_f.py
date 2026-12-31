"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerSerializationEvents.scenarioTriggerSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerSerializationEvent
    target = ScenarioTriggerTarget()
