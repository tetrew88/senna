"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingAccessEvents.hostPairingInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingInspected
    target = HostPairingTarget()
