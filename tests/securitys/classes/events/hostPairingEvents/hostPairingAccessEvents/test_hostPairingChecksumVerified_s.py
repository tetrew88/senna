"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingAccessEvents.hostPairingChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingChecksumVerified
    target = HostPairingTarget()
