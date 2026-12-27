"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedCreateNetworkMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateNetworkMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateNetworkMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateNetworkMonitor
    target = NetworkMonitorTarget()
