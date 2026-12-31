"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStorageErrors.failedRegisterScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterScenarioMonitor
    target = ScenarioMonitorTarget()
