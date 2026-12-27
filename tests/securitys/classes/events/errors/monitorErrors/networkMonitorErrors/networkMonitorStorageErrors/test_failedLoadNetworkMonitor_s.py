"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedLoadNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadNetworkMonitor
    target = NetworkMonitorTarget()
