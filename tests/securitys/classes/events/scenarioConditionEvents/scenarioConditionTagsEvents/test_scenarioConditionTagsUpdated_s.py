"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionTagsEvents.scenarioConditionTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionTagsUpdated
    target = ScenarioConditionTarget()
