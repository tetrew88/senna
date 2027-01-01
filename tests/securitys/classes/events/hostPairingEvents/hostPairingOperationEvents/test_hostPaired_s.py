"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPaired import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPaired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPaired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPaired
    target = HostPairingTarget()
