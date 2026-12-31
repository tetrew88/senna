"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionTagRemoved
    target = ScenarioActionTarget()
