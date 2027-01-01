"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingEvent
    target = HostPairingTarget()
