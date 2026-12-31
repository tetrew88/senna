"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioStarted
    target = ScenarioTarget()
