"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.failedCheckHostPairingEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHostPairingEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHostPairingEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHostPairingEquality
    target = HostPairingTarget()
