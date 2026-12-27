"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedSaveNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveNetworkMonitor
    target = NetworkMonitorTarget()
