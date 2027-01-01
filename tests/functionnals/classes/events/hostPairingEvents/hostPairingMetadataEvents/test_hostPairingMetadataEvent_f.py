"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingMetadataEvent
    target = HostPairingTarget()
