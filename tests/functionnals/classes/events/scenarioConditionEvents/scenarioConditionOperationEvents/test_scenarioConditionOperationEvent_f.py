"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionOperationEvents.scenarioConditionOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionOperationEvent
    target = ScenarioConditionTarget()
