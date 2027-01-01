"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingLifeCycleEvent
    target = HostPairingTarget()
