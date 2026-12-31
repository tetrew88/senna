"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioComparisonEvents.scenarioEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioEqualityChecked
    target = ScenarioTarget()
