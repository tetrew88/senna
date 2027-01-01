"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedLockHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockHostPairing
    target = HostPairingTarget()
