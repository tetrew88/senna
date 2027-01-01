"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingPriorityError
    target = HostPairingTarget()
