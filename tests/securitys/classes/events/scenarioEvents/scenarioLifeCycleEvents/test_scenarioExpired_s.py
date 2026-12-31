"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioExpired
    target = ScenarioTarget()
