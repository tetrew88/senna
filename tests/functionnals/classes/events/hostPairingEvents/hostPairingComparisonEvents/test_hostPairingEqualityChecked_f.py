"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingComparisonEvents.hostPairingEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingEqualityChecked
    target = HostPairingTarget()
