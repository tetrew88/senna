"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingInitialized
    target = HostPairingTarget()
