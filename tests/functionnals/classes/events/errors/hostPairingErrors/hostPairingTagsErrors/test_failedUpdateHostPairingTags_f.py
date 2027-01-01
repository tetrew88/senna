"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.failedUpdateHostPairingTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostPairingTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostPairingTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostPairingTags
    target = HostPairingTarget()
