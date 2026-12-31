"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionLifeCycleEvent
    target = ScenarioConditionTarget()
