"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingExpired
    target = HostPairingTarget()
