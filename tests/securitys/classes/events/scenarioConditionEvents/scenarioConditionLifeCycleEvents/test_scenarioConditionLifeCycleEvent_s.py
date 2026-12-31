"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionLifeCycleEvent
    target = ScenarioConditionTarget()
