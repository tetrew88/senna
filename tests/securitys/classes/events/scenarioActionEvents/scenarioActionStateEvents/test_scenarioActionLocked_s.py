"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionLocked
    target = ScenarioActionTarget()
