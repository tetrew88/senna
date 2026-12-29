"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedLockUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockUserMonitor
    target = UserMonitorTarget()
