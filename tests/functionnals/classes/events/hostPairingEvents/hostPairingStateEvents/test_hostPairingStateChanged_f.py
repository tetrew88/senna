"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingStateChanged
    target = HostPairingTarget()
