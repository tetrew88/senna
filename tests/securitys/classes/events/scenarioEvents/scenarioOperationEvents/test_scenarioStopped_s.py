"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioStopped
    target = ScenarioTarget()
