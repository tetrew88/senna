"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionInitialized
    target = ScenarioActionTarget()
