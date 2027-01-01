"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingSerializationErrors.hostPairingSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingSerializationError
    target = HostPairingTarget()
