"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedLockScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockScenarioMonitor
    target = ScenarioMonitorTarget()
