"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionComparisonEvents.scenarioConditionDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionDiffChecked
    target = ScenarioConditionTarget()
