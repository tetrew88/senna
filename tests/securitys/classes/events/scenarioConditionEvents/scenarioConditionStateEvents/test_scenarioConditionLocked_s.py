"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionLocked
    target = ScenarioConditionTarget()
