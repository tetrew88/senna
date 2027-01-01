"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingExpired
    target = HostPairingTarget()
