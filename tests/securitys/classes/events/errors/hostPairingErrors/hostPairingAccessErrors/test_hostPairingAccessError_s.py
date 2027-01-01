"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.hostPairingAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingAccessError
    target = HostPairingTarget()
