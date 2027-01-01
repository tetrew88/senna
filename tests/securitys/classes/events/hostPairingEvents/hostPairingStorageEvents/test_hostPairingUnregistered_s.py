"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingUnregistered
    target = HostPairingTarget()
