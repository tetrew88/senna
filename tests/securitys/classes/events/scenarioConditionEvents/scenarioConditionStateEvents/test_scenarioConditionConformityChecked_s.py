"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionConformityChecked
    target = ScenarioConditionTarget()
