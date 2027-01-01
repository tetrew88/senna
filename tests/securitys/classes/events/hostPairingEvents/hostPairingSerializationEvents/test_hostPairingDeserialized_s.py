"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingSerializationEvents.hostPairingDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingDeserialized
    target = HostPairingTarget()
