"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioUnregistered
    target = ScenarioTarget()
