"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStorageErrors.failedLoadHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadHostPairing
    target = HostPairingTarget()
