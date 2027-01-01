"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingSerializationEvents.hostPairingSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingSerializationEvent
    target = HostPairingTarget()
