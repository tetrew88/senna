"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.failedCheckNetworkMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkMonitorDiff
    target = NetworkMonitorTarget()
