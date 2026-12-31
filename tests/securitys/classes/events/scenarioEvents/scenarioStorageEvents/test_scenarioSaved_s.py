"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioSaved
    target = ScenarioTarget()
