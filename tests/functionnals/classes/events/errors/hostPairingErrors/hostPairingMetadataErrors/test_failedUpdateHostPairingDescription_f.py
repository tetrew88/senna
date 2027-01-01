"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostPairingDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostPairingDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostPairingDescription
    target = HostPairingTarget()
