"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionUnlocked
    target = ScenarioConditionTarget()
