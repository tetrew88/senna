"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingSerializationEvents.hostPairingSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingSerialized
    target = HostPairingTarget()
