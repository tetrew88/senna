"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedLoadHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadHostPairing
    target = HostPairingTarget()
