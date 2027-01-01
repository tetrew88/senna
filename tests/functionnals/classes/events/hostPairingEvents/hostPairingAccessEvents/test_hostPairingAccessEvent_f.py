"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingAccessEvents.hostPairingAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingAccessEvent
    target = HostPairingTarget()
