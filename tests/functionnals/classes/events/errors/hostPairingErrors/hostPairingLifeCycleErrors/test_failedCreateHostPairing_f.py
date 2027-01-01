"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedCreateHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateHostPairing
    target = HostPairingTarget()
