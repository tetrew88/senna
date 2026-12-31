"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedUnlockScenarioMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockScenarioMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockScenarioMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockScenarioMonitor
    target = ScenarioMonitorTarget()
