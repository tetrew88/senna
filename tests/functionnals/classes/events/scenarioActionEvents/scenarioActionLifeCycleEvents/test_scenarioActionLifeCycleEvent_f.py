"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionLifeCycleEvents.scenarioActionLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionLifeCycleEvent
    target = ScenarioActionTarget()
