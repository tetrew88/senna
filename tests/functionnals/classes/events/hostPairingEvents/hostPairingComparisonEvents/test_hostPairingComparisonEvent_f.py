"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingComparisonEvents.hostPairingComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingComparisonEvent
    target = HostPairingTarget()
