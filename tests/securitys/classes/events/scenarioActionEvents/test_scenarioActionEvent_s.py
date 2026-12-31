"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionEvent
    target = ScenarioActionTarget()
