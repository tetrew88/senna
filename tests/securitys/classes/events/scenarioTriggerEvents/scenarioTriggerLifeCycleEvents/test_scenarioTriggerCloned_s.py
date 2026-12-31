"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerCloned
    target = ScenarioTriggerTarget()
