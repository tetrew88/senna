"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionEvent
    target = ScenarioConditionTarget()
