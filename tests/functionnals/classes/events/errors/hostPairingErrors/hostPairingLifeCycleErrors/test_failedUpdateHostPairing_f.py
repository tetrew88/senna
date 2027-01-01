"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedUpdateHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostPairing
    target = HostPairingTarget()
