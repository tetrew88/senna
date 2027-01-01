"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostPairingDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostPairingDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostPairingDescription
    target = HostPairingTarget()
