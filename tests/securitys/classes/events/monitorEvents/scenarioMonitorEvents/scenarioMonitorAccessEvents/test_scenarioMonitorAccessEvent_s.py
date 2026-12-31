"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorAccessEvents.scenarioMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorAccessEvent
    target = ScenarioMonitorTarget()
