"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerStateChanged
    target = ScenarioTriggerTarget()
