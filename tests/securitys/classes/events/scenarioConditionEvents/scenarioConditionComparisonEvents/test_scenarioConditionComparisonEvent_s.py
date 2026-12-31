"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionComparisonEvents.scenarioConditionComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionComparisonEvent
    target = ScenarioConditionTarget()
