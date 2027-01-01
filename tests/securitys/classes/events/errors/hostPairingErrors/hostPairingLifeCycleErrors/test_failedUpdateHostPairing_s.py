"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedUpdateHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostPairing
    target = HostPairingTarget()
