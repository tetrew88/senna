"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.hostPairingLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingLifeCycleError
    target = HostPairingTarget()
