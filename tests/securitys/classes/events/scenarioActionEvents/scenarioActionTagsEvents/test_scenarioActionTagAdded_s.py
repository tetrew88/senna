"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionTagAdded
    target = ScenarioActionTarget()
