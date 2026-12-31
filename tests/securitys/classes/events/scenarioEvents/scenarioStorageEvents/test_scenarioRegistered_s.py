"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioRegistered
    target = ScenarioTarget()
