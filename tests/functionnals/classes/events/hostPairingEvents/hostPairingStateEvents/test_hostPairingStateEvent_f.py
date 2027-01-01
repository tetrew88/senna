"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingStateEvent
    target = HostPairingTarget()
