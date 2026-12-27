"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedUnlockNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockNetworkMonitor
    target = NetworkMonitorTarget()
