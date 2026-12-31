"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioEvent
    target = ScenarioTarget()
