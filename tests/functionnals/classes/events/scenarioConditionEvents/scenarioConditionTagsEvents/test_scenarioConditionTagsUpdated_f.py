"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionTagsUpdated
    target = ScenarioConditionTarget()
