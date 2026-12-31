"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionStateEvent
    target = ScenarioConditionTarget()
