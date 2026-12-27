"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.failedCheckNetworkMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkMonitorDiff
    target = NetworkMonitorTarget()
