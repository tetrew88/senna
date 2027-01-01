"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.invalidHostPairingChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidHostPairingChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidHostPairingChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidHostPairingChecksum
    target = HostPairingTarget()
