"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedInitializeNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeNetworkMonitor
    target = NetworkMonitorTarget()
