"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.hostPairingExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingExpiredError
    target = HostPairingTarget()
