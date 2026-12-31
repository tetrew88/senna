"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionOperationEvents.scenarioConditionOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionOperationEvent
    target = ScenarioConditionTarget()
