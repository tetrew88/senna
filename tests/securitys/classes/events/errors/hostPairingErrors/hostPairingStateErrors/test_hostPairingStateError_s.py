"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingStateError
    target = HostPairingTarget()
