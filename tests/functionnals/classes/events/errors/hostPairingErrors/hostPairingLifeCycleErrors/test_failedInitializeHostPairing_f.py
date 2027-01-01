"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedInitializeHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeHostPairing
    target = HostPairingTarget()
