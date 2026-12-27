"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedUpdateNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkMonitor
    target = NetworkMonitorTarget()
