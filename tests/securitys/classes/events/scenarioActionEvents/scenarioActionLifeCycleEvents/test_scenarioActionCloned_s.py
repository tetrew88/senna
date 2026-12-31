"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionCloned
    target = ScenarioActionTarget()
