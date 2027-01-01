"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.failedCheckHostPairingEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHostPairingEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHostPairingEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHostPairingEquality
    target = HostPairingTarget()
