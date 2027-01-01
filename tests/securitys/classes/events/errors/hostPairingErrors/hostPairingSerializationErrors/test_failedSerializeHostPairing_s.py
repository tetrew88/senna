"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingSerializationErrors.failedSerializeHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeHostPairing
    target = HostPairingTarget()
