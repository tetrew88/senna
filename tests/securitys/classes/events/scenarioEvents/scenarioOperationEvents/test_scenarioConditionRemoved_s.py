"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioConditionRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionRemoved
    target = ScenarioTarget()
