"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionComparisonEvents.scenarioActionComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionComparisonEvent
    target = ScenarioActionTarget()
