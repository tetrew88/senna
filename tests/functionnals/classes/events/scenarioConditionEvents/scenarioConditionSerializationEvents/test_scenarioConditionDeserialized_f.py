"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionSerializationEvents.scenarioConditionDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionDeserialized
    target = ScenarioConditionTarget()
