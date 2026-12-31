"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionSerializationEvents.scenarioConditionSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionSerializationEvent
    target = ScenarioConditionTarget()
