"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedUnlockNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockNetworkMonitor
    target = NetworkMonitorTarget()
