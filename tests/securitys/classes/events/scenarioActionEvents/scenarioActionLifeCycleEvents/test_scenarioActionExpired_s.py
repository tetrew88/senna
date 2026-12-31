"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionExpired
    target = ScenarioActionTarget()
