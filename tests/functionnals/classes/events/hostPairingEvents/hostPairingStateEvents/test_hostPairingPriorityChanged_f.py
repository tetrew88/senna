"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingPriorityChanged
    target = HostPairingTarget()
