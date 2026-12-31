"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioInitialized
    target = ScenarioTarget()
