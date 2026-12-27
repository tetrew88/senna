"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.failedCheckNetworkMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkMonitorEquality
    target = NetworkMonitorTarget()
