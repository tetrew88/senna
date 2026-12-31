"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerExpired
    target = ScenarioTriggerTarget()
