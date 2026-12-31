"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionSerializationEvents.scenarioActionSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionSerializationEvent
    target = ScenarioActionTarget()
