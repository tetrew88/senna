"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingComparisonEvents.hostPairingDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingDiffChecked
    target = HostPairingTarget()
