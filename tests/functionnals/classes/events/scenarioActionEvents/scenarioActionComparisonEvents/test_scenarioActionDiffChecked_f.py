"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionComparisonEvents.scenarioActionDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionDiffChecked
    target = ScenarioActionTarget()
