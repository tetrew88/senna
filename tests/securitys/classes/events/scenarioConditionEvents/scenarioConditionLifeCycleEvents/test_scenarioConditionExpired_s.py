"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionExpired
    target = ScenarioConditionTarget()
