"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionComparisonEvents.scenarioConditionDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionDiffChecked
    target = ScenarioConditionTarget()
