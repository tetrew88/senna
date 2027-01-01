"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedChangeHostPairingState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHostPairingState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHostPairingState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHostPairingState
    target = HostPairingTarget()
