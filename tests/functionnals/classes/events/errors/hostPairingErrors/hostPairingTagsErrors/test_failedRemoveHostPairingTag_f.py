"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.failedRemoveHostPairingTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveHostPairingTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveHostPairingTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveHostPairingTag
    target = HostPairingTarget()
