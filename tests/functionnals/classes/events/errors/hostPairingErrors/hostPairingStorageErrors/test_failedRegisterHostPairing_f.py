"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedRegisterHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterHostPairing
    target = HostPairingTarget()
