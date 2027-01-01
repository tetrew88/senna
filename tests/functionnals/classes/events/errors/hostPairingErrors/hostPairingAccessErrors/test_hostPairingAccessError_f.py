"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.hostPairingAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingAccessError
    target = HostPairingTarget()
