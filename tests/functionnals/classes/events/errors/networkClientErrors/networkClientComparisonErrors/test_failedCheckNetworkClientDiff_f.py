"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.failedCheckNetworkClientDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkClientDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkClientDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkClientDiff
    target = NetworkClientTarget()
