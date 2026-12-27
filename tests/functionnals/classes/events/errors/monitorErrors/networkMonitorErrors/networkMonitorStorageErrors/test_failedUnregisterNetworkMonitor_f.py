"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedUnregisterNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterNetworkMonitor
    target = NetworkMonitorTarget()
