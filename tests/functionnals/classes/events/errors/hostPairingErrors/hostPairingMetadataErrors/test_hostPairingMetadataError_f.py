"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.hostPairingMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingMetadataError
    target = HostPairingTarget()
