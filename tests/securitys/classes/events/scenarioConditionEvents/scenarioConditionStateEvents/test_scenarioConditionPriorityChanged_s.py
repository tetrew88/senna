"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionPriorityChanged
    target = ScenarioConditionTarget()
