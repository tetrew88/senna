"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedUnregisterUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterUserMonitor
    target = UserMonitorTarget()
