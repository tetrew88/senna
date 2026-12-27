"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.failedInspectNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectNetworkMonitor
    target = NetworkMonitorTarget()
