"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerLifeCycleEvent
    target = ScenarioTriggerTarget()
