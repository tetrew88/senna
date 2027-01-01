"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedStopHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopHostPairing
    target = HostPairingTarget()
