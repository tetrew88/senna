"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingUnlocked
    target = HostPairingTarget()
