"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedStopScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopScenarioMonitor
    target = ScenarioMonitorTarget()
