"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionComparisonEvents.scenarioActionDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionDiffChecked
    target = ScenarioActionTarget()
