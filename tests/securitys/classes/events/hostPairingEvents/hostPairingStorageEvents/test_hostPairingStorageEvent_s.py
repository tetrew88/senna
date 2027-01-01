"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingStorageEvent
    target = HostPairingTarget()
