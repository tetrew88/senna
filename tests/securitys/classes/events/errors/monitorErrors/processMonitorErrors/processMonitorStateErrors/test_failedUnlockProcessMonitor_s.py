"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedUnlockProcessMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockProcessMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockProcessMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockProcessMonitor
    target = ProcessMonitorTarget()
