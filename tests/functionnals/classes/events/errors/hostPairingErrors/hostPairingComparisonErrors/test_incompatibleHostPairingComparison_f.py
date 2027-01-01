"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.incompatibleHostPairingComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleHostPairingComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleHostPairingComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleHostPairingComparison
    target = HostPairingTarget()
