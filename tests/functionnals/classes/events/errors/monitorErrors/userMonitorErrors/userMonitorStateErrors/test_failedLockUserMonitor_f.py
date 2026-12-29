"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedLockUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockUserMonitor
    target = UserMonitorTarget()
