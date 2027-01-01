"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingError
    target = HostPairingTarget()
