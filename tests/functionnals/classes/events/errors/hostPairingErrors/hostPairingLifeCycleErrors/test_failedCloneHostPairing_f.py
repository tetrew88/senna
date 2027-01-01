"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedCloneHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneHostPairing
    target = HostPairingTarget()
