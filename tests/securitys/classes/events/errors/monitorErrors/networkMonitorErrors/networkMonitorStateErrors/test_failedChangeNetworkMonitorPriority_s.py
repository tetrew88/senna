"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedChangeNetworkMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeNetworkMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeNetworkMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeNetworkMonitorPriority
    target = NetworkMonitorTarget()
