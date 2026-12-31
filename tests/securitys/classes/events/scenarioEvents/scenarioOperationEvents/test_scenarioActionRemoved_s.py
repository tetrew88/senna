"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioActionRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionRemoved
    target = ScenarioTarget()
