"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerComparisonEvents.scenarioTriggerDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerDiffChecked
    target = ScenarioTriggerTarget()
