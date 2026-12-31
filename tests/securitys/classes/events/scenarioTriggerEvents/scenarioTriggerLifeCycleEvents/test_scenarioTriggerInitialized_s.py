"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerInitialized
    target = ScenarioTriggerTarget()
