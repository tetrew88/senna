"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedStopSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopSystemMonitor
    target = SystemMonitorTarget()
