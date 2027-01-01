"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.hostPairingOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingOperationError
    target = HostPairingTarget()
