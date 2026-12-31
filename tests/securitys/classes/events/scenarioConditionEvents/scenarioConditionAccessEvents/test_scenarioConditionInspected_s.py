"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionAccessEvents.scenarioConditionInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionInspected
    target = ScenarioConditionTarget()
