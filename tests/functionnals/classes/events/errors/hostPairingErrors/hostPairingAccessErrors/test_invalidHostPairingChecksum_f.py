"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAccessErrors.invalidHostPairingChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidHostPairingChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidHostPairingChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidHostPairingChecksum
    target = HostPairingTarget()
