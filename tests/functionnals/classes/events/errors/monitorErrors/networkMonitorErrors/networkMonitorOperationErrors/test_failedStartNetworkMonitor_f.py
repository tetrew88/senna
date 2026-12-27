"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedStartNetworkMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartNetworkMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartNetworkMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartNetworkMonitor
    target = NetworkMonitorTarget()
