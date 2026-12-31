"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioStorageEvent
    target = ScenarioTarget()
