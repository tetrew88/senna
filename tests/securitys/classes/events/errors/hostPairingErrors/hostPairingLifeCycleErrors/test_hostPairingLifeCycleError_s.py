"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.hostPairingLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingLifeCycleError
    target = HostPairingTarget()
