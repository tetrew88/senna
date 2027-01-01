"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingReadOnlyError
    target = HostPairingTarget()
