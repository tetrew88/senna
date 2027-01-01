"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedResetHostPairingTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetHostPairingTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetHostPairingTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetHostPairingTimeToLive
    target = HostPairingTarget()
