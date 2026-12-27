"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.failedCheckNetworkServerDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkServerDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkServerDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkServerDiff
    target = NetworkServerTarget()
