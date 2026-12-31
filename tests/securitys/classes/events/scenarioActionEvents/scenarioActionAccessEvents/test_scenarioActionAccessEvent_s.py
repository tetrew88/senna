"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionAccessEvents.scenarioActionAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionAccessEvent
    target = ScenarioActionTarget()
