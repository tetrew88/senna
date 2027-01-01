"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedDisableHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableHostPairing
    target = HostPairingTarget()
