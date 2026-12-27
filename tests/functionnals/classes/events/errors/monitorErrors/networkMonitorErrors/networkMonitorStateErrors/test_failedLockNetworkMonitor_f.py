"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedLockNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockNetworkMonitor
    target = NetworkMonitorTarget()
