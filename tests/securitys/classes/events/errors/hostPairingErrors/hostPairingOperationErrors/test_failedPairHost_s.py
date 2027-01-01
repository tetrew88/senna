"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedPairHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedPairHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedPairHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedPairHost
    target = HostPairingTarget()
