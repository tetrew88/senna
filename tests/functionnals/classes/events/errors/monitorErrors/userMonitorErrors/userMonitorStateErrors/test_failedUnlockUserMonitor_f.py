"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedUnlockUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockUserMonitor
    target = UserMonitorTarget()
