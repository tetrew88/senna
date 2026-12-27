"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.failedRegisterNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterNetworkMonitor
    target = NetworkMonitorTarget()
