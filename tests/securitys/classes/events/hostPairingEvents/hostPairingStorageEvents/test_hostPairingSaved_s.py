"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingSaved
    target = HostPairingTarget()
