"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioStateEvent
    target = ScenarioTarget()
