"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedStartHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartHostPairing
    target = HostPairingTarget()
