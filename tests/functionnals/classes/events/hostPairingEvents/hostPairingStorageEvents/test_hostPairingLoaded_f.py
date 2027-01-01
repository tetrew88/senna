"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingLoaded
    target = HostPairingTarget()
