"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.failedCheckNetworkMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkMonitorEquality
    target = NetworkMonitorTarget()
