"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStorageEvents.scenarioStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioStorageEvent
    target = ScenarioTarget()
