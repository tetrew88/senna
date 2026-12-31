"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerPriorityChanged
    target = ScenarioTriggerTarget()
