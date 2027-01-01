"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostPairingIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostPairingIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostPairingIdentity
    target = HostPairingTarget()
