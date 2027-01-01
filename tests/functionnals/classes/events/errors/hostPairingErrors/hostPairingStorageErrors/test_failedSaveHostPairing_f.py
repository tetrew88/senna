"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedSaveHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveHostPairing
    target = HostPairingTarget()
