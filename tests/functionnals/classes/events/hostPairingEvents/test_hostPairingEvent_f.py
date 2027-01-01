"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingEvent
    target = HostPairingTarget()
