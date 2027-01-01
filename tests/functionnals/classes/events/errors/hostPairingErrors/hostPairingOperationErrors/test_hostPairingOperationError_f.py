"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.hostPairingOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingOperationError
    target = HostPairingTarget()
