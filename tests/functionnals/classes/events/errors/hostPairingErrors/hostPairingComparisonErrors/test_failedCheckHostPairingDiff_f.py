"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.failedCheckHostPairingDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHostPairingDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHostPairingDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHostPairingDiff
    target = HostPairingTarget()
