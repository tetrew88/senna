"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedRegisterNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterNetworkMonitor
    target = NetworkMonitorTarget()
