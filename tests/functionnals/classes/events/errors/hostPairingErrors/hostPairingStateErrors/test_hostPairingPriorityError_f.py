"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.hostPairingPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingPriorityError
    target = HostPairingTarget()
