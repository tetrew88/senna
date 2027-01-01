"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingLifeCycleEvent
    target = HostPairingTarget()
