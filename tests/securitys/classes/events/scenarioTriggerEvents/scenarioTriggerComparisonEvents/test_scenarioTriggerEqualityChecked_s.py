"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerComparisonEvents.scenarioTriggerEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerEqualityChecked
    target = ScenarioTriggerTarget()
