"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingRegistered
    target = HostPairingTarget()
