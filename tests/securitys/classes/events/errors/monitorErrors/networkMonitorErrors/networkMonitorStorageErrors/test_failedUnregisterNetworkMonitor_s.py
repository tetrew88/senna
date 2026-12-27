"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedUnregisterNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterNetworkMonitor
    target = NetworkMonitorTarget()
