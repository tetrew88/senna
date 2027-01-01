"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedDisableHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableHostPairing
    target = HostPairingTarget()
