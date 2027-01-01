"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingReadOnlyError
    target = HostPairingTarget()
