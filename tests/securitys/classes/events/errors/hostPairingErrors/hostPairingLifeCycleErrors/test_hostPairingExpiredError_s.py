"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.hostPairingExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingExpiredError
    target = HostPairingTarget()
