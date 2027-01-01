"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.hostPairingAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingAccessDenied
    target = HostPairingTarget()
