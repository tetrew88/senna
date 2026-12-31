"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionSerializationEvents.scenarioConditionDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionDeserialized
    target = ScenarioConditionTarget()
