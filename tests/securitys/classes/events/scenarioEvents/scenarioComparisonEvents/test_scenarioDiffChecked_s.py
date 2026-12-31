"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioComparisonEvents.scenarioDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioDiffChecked
    target = ScenarioTarget()
