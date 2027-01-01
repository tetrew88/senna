"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingComparisonErrors.hostPairingComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingComparisonError
    target = HostPairingTarget()
