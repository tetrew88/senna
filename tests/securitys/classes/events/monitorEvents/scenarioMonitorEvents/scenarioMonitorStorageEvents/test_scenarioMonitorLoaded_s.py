"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorLoaded
    target = ScenarioMonitorTarget()
