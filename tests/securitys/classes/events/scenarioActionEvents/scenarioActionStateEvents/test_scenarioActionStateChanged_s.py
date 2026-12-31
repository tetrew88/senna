"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionStateChanged
    target = ScenarioActionTarget()
