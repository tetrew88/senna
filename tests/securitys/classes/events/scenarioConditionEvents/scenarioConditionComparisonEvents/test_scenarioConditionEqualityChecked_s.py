"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionComparisonEvents.scenarioConditionEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionEqualityChecked
    target = ScenarioConditionTarget()
