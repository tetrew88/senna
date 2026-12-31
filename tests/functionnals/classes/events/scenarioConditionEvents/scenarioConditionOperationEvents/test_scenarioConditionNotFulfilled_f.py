"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionOperationEvents.scenarioConditionNotFulfilled import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionNotFulfilled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionNotFulfilled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionNotFulfilled
    target = ScenarioConditionTarget()
