"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.failedAddHostPairingTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddHostPairingTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddHostPairingTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddHostPairingTag
    target = HostPairingTarget()
