"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedLoadNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadNetworkMonitor
    target = NetworkMonitorTarget()
