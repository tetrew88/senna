"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingUnlocked
    target = HostPairingTarget()
