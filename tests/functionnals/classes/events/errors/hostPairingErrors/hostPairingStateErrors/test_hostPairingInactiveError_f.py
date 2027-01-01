"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingInactiveError
    target = HostPairingTarget()
