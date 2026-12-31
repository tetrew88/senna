"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionSerializationEvents.scenarioActionDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionDeserialized
    target = ScenarioActionTarget()
