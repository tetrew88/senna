"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTagRemoved
    target = ScenarioTarget()
