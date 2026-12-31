"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorComparisonEvents.scenarioMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorDiffChecked
    target = ScenarioMonitorTarget()
