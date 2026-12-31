"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioSerializationEvents.scenarioDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioDeserialized
    target = ScenarioTarget()
