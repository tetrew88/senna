"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.failedCheckNetworkServerEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkServerEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkServerEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkServerEquality
    target = NetworkServerTarget()
