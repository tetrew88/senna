"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingPriorityChanged
    target = HostPairingTarget()
