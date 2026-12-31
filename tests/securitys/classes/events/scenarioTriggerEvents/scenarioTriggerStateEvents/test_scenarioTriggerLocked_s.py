"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerLocked
    target = ScenarioTriggerTarget()
