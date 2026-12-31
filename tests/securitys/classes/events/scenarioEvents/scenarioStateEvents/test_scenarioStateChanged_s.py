"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioStateChanged
    target = ScenarioTarget()
