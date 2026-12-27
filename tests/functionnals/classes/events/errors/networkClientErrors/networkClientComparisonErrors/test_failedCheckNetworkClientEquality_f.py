"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.failedCheckNetworkClientEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkClientEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkClientEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkClientEquality
    target = NetworkClientTarget()
