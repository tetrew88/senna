"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorUnregistered
    target = ScenarioMonitorTarget()
