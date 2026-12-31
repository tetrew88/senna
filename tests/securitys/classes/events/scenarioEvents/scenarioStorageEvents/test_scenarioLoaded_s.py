"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioLoaded
    target = ScenarioTarget()
