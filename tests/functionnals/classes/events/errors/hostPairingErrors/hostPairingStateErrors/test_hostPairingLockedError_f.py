"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingLockedError
    target = HostPairingTarget()
