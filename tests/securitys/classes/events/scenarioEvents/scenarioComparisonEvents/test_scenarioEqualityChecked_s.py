"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioComparisonEvents.scenarioEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioEqualityChecked
    target = ScenarioTarget()
