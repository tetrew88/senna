"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerComparisonEvents.scenarioTriggerEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerEqualityChecked
    target = ScenarioTriggerTarget()
