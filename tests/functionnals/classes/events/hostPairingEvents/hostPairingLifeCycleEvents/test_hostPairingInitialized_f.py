"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingInitialized
    target = HostPairingTarget()
