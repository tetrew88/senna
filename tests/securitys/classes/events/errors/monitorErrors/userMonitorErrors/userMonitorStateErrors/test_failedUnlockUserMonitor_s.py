"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedUnlockUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockUserMonitor
    target = UserMonitorTarget()
