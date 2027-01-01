"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingActiveError
    target = HostPairingTarget()
