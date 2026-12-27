"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedActivateNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateNetworkMonitor
    target = NetworkMonitorTarget()
