"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedLockProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockProcessMonitor
    target = ProcessMonitorTarget()
