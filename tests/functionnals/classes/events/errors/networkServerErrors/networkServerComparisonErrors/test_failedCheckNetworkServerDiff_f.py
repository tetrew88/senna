"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.failedCheckNetworkServerDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkServerDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkServerDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkServerDiff
    target = NetworkServerTarget()
