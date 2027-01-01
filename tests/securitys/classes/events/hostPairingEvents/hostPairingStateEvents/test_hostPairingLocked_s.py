"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingLocked
    target = HostPairingTarget()
