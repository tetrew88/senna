"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionStateEvent
    target = ScenarioActionTarget()
