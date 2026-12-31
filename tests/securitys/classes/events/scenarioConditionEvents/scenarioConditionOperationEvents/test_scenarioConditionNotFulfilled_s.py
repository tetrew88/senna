"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionOperationEvents.scenarioConditionNotFulfilled import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionNotFulfilled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionNotFulfilled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionNotFulfilled
    target = ScenarioConditionTarget()
