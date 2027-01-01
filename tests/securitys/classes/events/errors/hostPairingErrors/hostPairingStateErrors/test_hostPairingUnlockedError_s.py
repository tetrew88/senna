"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingUnlockedError
    target = HostPairingTarget()
