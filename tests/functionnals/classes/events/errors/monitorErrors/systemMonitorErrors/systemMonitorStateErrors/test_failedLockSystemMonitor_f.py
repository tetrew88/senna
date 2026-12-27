"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedLockSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockSystemMonitor
    target = SystemMonitorTarget()
