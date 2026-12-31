"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorEvent
    target = ScenarioMonitorTarget()
