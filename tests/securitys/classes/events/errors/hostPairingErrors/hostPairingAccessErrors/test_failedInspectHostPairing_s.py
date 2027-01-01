"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.failedInspectHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectHostPairing
    target = HostPairingTarget()
