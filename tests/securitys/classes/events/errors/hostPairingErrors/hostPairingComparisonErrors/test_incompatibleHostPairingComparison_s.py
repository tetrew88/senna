"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.incompatibleHostPairingComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleHostPairingComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleHostPairingComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleHostPairingComparison
    target = HostPairingTarget()
