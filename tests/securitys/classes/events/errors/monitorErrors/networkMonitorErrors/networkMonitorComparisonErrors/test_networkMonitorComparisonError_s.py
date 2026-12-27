"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.networkMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorComparisonError
    target = NetworkMonitorTarget()
