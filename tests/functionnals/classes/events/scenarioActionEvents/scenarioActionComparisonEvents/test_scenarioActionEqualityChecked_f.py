"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionComparisonEvents.scenarioActionEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionEqualityChecked
    target = ScenarioActionTarget()
