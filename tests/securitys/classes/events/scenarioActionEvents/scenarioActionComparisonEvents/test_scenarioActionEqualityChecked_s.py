"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionComparisonEvents.scenarioActionEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionEqualityChecked
    target = ScenarioActionTarget()
