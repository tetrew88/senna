"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionStateChanged
    target = ScenarioConditionTarget()
