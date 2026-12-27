"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedStopSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopSystemMonitor
    target = SystemMonitorTarget()
