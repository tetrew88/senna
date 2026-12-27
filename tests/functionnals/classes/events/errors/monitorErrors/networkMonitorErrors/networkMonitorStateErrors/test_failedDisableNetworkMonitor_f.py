"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedDisableNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableNetworkMonitor
    target = NetworkMonitorTarget()
