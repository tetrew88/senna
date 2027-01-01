"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingSerializationEvents.hostPairingSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingSerializationEvent
    target = HostPairingTarget()
