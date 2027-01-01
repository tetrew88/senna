"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingInactiveError
    target = HostPairingTarget()
