"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.failedUpdateHostPairingTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostPairingTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostPairingTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostPairingTags
    target = HostPairingTarget()
