"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedActivateHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateHostPairing
    target = HostPairingTarget()
