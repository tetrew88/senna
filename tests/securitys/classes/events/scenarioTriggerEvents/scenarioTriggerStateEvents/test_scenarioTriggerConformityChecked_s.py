"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerConformityChecked
    target = ScenarioTriggerTarget()
