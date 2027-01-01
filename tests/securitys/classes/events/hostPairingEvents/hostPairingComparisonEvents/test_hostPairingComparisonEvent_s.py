"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingComparisonEvents.hostPairingComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingComparisonEvent
    target = HostPairingTarget()
