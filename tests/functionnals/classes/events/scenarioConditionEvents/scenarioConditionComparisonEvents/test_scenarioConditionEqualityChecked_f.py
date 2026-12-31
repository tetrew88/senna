"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionComparisonEvents.scenarioConditionEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionEqualityChecked
    target = ScenarioConditionTarget()
