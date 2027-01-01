"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingStateError
    target = HostPairingTarget()
