"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedUpdateHostPairingTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHostPairingTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHostPairingTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHostPairingTimeToLive
    target = HostPairingTarget()
