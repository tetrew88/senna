"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionSerializationEvents.scenarioActionSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionSerialized
    target = ScenarioActionTarget()
