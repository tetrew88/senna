"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.failedCheckNetworkClientDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkClientDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkClientDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkClientDiff
    target = NetworkClientTarget()
