"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.failedInspectNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectNetworkMonitor
    target = NetworkMonitorTarget()
