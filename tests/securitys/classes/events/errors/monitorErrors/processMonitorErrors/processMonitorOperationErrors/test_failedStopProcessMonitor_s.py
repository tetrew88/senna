"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedStopProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopProcessMonitor
    target = ProcessMonitorTarget()
