"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioRecovered import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioRecovered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioRecovered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioRecovered
    target = ScenarioTarget()
