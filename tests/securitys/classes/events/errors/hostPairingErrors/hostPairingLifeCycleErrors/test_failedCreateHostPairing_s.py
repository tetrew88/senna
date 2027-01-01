"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedCreateHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateHostPairing
    target = HostPairingTarget()
