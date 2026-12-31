"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerEvent
    target = ScenarioTriggerTarget()
