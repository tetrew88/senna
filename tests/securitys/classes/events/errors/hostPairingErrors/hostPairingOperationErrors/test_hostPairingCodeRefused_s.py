"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.hostPairingCodeRefused import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingCodeRefused_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingCodeRefused

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingCodeRefused
    target = HostPairingTarget()
