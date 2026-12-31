"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerUnlocked
    target = ScenarioTriggerTarget()
