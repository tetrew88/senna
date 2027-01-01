"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingMetadataEvent
    target = HostPairingTarget()
