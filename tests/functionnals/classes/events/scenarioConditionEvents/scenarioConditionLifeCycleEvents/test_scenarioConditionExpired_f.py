"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionExpired
    target = ScenarioConditionTarget()
