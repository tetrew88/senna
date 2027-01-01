"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedChangeHostPairingState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeHostPairingState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeHostPairingState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeHostPairingState
    target = HostPairingTarget()
