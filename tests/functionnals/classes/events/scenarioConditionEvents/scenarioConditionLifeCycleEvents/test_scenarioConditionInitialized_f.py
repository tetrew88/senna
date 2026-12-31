"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionLifeCycleEvents.scenarioConditionInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionInitialized
    target = ScenarioConditionTarget()
