"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPaired import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPaired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPaired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPaired
    target = HostPairingTarget()
