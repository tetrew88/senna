"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerAccessEvents.scenarioTriggerAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerAccessEvent
    target = ScenarioTriggerTarget()
