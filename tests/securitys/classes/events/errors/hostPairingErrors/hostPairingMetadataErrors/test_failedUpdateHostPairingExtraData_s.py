"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostPairingExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostPairingExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostPairingExtraData
    target = HostPairingTarget()
