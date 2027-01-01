"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedStopHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopHostPairing
    target = HostPairingTarget()
