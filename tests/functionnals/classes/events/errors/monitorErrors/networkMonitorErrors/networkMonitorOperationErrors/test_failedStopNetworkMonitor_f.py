"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedStopNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopNetworkMonitor
    target = NetworkMonitorTarget()
