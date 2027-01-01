"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedUnlockHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockHostPairing
    target = HostPairingTarget()
