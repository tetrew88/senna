"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedStopNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopNetworkMonitor
    target = NetworkMonitorTarget()
