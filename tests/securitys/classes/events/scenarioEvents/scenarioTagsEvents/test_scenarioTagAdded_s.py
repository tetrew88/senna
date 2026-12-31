"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTagAdded
    target = ScenarioTarget()
