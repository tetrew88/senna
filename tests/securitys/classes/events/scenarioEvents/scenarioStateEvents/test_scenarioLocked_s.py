"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioLocked
    target = ScenarioTarget()
