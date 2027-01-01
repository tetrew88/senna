"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStorageEvents.hostPairingUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingUnregistered
    target = HostPairingTarget()
