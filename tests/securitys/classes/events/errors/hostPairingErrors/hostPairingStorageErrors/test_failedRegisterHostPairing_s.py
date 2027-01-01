"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedRegisterHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterHostPairing
    target = HostPairingTarget()
