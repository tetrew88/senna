"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionPriorityChanged
    target = ScenarioConditionTarget()
