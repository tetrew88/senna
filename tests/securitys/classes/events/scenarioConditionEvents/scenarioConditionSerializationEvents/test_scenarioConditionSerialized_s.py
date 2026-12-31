"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionSerializationEvents.scenarioConditionSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionSerialized
    target = ScenarioConditionTarget()
