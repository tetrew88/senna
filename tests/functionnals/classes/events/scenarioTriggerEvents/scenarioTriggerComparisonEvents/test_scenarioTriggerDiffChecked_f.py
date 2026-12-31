"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerComparisonEvents.scenarioTriggerDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerDiffChecked
    target = ScenarioTriggerTarget()
