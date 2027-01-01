"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedSaveHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveHostPairing
    target = HostPairingTarget()
