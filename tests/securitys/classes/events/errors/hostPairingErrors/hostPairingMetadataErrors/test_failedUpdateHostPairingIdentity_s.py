"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostPairingIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostPairingIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostPairingIdentity
    target = HostPairingTarget()
