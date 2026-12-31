"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioComparisonEvents.scenarioDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioDiffChecked
    target = ScenarioTarget()
