"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorComparisonEvents.scenarioMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorComparisonEvent
    target = ScenarioMonitorTarget()
