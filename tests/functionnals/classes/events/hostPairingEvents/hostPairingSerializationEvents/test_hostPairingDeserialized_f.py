"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingSerializationEvents.hostPairingDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingDeserialized
    target = HostPairingTarget()
