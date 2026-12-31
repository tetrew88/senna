"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionOperationEvent
    target = ScenarioActionTarget()
