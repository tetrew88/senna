"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingLockedError
    target = HostPairingTarget()
