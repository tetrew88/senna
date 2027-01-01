"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedStartHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartHostPairing
    target = HostPairingTarget()
