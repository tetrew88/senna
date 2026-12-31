"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerStateEvent
    target = ScenarioTriggerTarget()
