"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingSerializationErrors.failedDeserializeHostPairing import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeHostPairing_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeHostPairing

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeHostPairing
    target = HostPairingTarget()
