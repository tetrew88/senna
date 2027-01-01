"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingStorageEvent
    target = HostPairingTarget()
