"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingComparisonEvents.hostPairingEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingEqualityChecked
    target = HostPairingTarget()
