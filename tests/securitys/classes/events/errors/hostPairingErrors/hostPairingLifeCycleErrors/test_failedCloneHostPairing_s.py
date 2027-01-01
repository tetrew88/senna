"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedCloneHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneHostPairing
    target = HostPairingTarget()
