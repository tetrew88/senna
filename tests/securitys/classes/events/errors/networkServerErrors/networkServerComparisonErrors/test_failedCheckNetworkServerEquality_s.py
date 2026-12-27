"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.failedCheckNetworkServerEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkServerEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkServerEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkServerEquality
    target = NetworkServerTarget()
