"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedSaveScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveScenarioMonitor
    target = ScenarioMonitorTarget()
