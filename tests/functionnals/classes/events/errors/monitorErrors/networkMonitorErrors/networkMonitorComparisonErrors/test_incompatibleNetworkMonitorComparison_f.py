"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.incompatibleNetworkMonitorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleNetworkMonitorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleNetworkMonitorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleNetworkMonitorComparison
    target = NetworkMonitorTarget()
