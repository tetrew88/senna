"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedStartProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartProcessMonitor
    target = ProcessMonitorTarget()
