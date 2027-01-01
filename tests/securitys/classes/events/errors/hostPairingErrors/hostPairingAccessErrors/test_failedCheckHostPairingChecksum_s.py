"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.failedCheckHostPairingChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHostPairingChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHostPairingChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHostPairingChecksum
    target = HostPairingTarget()
