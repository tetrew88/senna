"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioLifeCycleEvents.scenarioLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioLifeCycleEvent
    target = ScenarioTarget()
