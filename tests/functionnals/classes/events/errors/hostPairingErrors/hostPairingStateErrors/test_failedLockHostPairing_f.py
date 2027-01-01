"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedLockHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockHostPairing
    target = HostPairingTarget()
