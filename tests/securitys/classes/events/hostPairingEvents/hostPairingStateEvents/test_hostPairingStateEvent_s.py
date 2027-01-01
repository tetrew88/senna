"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingStateEvent
    target = HostPairingTarget()
