"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedStopScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopScenarioMonitor
    target = ScenarioMonitorTarget()
