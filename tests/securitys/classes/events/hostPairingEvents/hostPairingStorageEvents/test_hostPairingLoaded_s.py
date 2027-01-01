"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingLoaded
    target = HostPairingTarget()
