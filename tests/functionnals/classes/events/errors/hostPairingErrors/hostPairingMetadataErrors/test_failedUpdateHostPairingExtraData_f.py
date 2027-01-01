"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostPairingExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostPairingExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostPairingExtraData
    target = HostPairingTarget()
