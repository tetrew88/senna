"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.failedAddHostPairingTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddHostPairingTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddHostPairingTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddHostPairingTag
    target = HostPairingTarget()
