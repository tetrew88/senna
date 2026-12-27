"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedActivateNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateNetworkMonitor
    target = NetworkMonitorTarget()
