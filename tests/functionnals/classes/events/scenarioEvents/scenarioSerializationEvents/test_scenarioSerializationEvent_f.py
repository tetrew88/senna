"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioSerializationEvents.scenarioSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioSerializationEvent
    target = ScenarioTarget()
