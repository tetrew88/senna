"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingStarted
    target = HostPairingTarget()
