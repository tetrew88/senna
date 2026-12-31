"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionSerializationEvents.scenarioConditionSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionSerialized
    target = ScenarioConditionTarget()
