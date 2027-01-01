"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.hostPairingStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingStorageError
    target = HostPairingTarget()
