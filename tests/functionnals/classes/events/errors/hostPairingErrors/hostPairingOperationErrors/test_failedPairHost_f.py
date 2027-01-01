"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedPairHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedPairHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedPairHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedPairHost
    target = HostPairingTarget()
