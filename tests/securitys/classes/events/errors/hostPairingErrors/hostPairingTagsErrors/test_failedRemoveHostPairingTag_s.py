"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.failedRemoveHostPairingTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveHostPairingTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveHostPairingTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveHostPairingTag
    target = HostPairingTarget()
