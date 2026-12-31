"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionUnlocked
    target = ScenarioConditionTarget()
