"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.hostPairingComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingComparisonError
    target = HostPairingTarget()
