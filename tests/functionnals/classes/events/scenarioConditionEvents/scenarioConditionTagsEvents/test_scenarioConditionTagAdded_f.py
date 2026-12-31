"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionTagAdded
    target = ScenarioConditionTarget()
