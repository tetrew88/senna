"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorLifeCycleEvents.scenarioMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorInitialized
    target = ScenarioMonitorTarget()
