"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.hostPairingCodeRefused import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingCodeRefused_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingCodeRefused

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingCodeRefused
    target = HostPairingTarget()
