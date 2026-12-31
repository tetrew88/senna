"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorStorageEvent
    target = ScenarioMonitorTarget()
