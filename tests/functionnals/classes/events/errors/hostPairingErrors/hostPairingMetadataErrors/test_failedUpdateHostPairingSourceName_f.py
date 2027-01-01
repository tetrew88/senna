"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingMetadataErrors.failedUpdateHostPairingSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostPairingSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostPairingSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostPairingSourceName
    target = HostPairingTarget()
