"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingSerializationErrors.hostPairingSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingSerializationError
    target = HostPairingTarget()
