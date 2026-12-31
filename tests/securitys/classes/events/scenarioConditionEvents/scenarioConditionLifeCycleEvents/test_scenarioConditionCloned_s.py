"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionCloned
    target = ScenarioConditionTarget()
