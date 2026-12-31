"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioComparisonEvents.scenarioComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioComparisonEvent
    target = ScenarioTarget()
