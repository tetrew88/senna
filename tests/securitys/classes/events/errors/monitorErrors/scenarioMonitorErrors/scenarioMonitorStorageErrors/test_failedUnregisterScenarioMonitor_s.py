"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedUnregisterScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterScenarioMonitor
    target = ScenarioMonitorTarget()
