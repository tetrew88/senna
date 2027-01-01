"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingCloned
    target = HostPairingTarget()
