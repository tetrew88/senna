"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorStorageEvent
    target = ScenarioMonitorTarget()
