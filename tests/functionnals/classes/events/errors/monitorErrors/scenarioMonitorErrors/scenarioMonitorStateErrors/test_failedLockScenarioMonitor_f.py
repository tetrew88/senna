"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedLockScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockScenarioMonitor
    target = ScenarioMonitorTarget()
