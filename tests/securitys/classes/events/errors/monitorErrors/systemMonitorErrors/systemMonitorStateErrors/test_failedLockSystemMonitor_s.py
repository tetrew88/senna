"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedLockSystemMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockSystemMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockSystemMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockSystemMonitor
    target = SystemMonitorTarget()
