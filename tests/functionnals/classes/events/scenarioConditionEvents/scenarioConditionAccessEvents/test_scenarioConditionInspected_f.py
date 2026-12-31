"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionAccessEvents.scenarioConditionInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionInspected
    target = ScenarioConditionTarget()
