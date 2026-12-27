"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedLockNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockNetworkMonitor
    target = NetworkMonitorTarget()
