"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingCloned
    target = HostPairingTarget()
