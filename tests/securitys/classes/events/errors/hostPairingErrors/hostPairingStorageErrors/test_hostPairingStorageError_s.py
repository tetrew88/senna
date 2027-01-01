"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.hostPairingStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingStorageError
    target = HostPairingTarget()
