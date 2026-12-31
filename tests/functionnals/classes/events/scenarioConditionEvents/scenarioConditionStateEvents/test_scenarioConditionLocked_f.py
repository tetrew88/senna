"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionStateEvents.scenarioConditionLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionLocked
    target = ScenarioConditionTarget()
