"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.incompatibleNetworkMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleNetworkMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleNetworkMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleNetworkMonitorComparison
    target = NetworkMonitorTarget()
