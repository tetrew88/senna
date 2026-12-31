"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioLifeCycleEvent
    target = ScenarioTarget()
