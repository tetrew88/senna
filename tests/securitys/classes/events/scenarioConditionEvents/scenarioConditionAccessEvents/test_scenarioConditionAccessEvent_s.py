"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionAccessEvents.scenarioConditionAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionAccessEvent
    target = ScenarioConditionTarget()
