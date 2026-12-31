"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionStateEvent
    target = ScenarioConditionTarget()
