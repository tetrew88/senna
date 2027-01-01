"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingActiveError
    target = HostPairingTarget()
