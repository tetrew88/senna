"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerOperationEvents.scenarioTriggerOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerOperationEvent
    target = ScenarioTriggerTarget()
