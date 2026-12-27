"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorComparisonErrors.networkMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorComparisonError
    target = NetworkMonitorTarget()
