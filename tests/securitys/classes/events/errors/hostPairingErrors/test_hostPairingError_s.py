"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingError
    target = HostPairingTarget()
