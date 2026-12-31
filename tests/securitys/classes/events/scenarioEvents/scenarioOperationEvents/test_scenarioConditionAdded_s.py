"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioConditionAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionAdded
    target = ScenarioTarget()
