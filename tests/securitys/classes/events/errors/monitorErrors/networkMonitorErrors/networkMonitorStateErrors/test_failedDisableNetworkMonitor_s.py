"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedDisableNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableNetworkMonitor
    target = NetworkMonitorTarget()
