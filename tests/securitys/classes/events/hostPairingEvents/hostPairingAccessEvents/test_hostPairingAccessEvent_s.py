"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingAccessEvents.hostPairingAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingAccessEvent
    target = HostPairingTarget()
