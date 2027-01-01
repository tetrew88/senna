"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingLocked
    target = HostPairingTarget()
