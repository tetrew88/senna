"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedUnlockHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockHostPairing
    target = HostPairingTarget()
