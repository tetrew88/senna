"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorComparisonEvents.scenarioMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorDiffChecked
    target = ScenarioMonitorTarget()
