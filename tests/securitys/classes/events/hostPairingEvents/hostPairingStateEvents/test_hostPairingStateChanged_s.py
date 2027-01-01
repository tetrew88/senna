"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingStateChanged
    target = HostPairingTarget()
