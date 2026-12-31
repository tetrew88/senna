"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorComparisonEvents.scenarioMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorComparisonEvent
    target = ScenarioMonitorTarget()
