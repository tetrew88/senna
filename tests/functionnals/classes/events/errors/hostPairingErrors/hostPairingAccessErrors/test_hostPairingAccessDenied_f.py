"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.hostPairingAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingAccessDenied
    target = HostPairingTarget()
