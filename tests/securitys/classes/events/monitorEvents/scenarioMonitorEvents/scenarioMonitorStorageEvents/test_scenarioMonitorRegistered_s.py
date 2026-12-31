"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorRegistered
    target = ScenarioMonitorTarget()
