"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingSerializationErrors.failedSerializeHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeHostPairing
    target = HostPairingTarget()
