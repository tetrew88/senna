"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingStarted
    target = HostPairingTarget()
