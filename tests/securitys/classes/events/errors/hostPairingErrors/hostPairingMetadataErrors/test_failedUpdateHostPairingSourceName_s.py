"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostPairingSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostPairingSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostPairingSourceName
    target = HostPairingTarget()
