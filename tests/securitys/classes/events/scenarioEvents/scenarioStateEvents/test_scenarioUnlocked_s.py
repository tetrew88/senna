"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioUnlocked
    target = ScenarioTarget()
