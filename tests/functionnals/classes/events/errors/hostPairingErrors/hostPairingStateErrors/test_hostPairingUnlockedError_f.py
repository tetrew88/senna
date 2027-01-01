"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingUnlockedError
    target = HostPairingTarget()
