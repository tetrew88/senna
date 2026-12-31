"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedLoadScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadScenarioMonitor
    target = ScenarioMonitorTarget()
