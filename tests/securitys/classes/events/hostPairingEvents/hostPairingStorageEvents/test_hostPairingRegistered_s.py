"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingRegistered
    target = HostPairingTarget()
