"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.failedCheckNetworkClientEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkClientEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkClientEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkClientEquality
    target = NetworkClientTarget()
