"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingOperationEvent
    target = HostPairingTarget()
