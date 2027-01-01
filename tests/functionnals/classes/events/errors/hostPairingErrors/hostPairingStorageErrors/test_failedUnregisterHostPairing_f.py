"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedUnregisterHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterHostPairing
    target = HostPairingTarget()
