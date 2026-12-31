"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionStateChanged
    target = ScenarioConditionTarget()
