"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingAccessEvents.hostPairingInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingInspected
    target = HostPairingTarget()
