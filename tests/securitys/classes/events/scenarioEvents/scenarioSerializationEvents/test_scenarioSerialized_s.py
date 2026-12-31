"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioSerializationEvents.scenarioSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioSerialized
    target = ScenarioTarget()
