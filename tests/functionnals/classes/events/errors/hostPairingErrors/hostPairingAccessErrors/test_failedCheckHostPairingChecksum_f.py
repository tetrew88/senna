"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.failedCheckHostPairingChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHostPairingChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHostPairingChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHostPairingChecksum
    target = HostPairingTarget()
