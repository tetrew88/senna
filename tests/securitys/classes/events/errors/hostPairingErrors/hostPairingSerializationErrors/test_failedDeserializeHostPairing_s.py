"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingSerializationErrors.failedDeserializeHostPairing import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeHostPairing_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeHostPairing

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeHostPairing
    target = HostPairingTarget()
