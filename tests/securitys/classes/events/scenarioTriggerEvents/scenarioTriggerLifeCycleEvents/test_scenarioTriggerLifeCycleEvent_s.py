"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerLifeCycleEvent
    target = ScenarioTriggerTarget()
