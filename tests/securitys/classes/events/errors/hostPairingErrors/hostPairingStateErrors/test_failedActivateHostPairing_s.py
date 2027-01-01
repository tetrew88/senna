"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedActivateHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateHostPairing
    target = HostPairingTarget()
