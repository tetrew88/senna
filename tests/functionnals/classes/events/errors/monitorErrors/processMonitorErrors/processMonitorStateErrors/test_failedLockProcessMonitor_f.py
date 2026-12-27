"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedLockProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockProcessMonitor
    target = ProcessMonitorTarget()
