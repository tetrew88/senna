"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingOperationEvent
    target = HostPairingTarget()
