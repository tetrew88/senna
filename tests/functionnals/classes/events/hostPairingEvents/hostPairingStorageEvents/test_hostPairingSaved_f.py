"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingSaved
    target = HostPairingTarget()
