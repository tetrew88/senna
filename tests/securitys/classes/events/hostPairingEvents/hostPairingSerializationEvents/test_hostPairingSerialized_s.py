"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingSerializationEvents.hostPairingSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingSerialized
    target = HostPairingTarget()
