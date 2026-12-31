"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerComparisonEvents.scenarioTriggerComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerComparisonEvent
    target = ScenarioTriggerTarget()
