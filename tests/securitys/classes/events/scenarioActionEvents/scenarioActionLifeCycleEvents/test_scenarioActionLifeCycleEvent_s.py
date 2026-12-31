"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionLifeCycleEvent
    target = ScenarioActionTarget()
