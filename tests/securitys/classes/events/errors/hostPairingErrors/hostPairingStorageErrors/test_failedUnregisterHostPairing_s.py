"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedUnregisterHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterHostPairing
    target = HostPairingTarget()
