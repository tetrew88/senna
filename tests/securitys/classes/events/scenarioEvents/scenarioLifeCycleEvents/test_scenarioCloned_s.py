"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioCloned
    target = ScenarioTarget()
