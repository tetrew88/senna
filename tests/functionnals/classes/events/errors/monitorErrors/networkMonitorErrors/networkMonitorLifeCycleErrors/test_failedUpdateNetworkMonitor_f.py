"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.failedUpdateNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNetworkMonitor
    target = NetworkMonitorTarget()
