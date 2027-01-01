"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingAccessEvents.hostPairingChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingChecksumVerified
    target = HostPairingTarget()
