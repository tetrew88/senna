"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.hostPairingMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingMetadataError
    target = HostPairingTarget()
