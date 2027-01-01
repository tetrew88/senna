"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedInitializeHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeHostPairing
    target = HostPairingTarget()
