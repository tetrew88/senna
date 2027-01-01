"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedResetHostPairingTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetHostPairingTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetHostPairingTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetHostPairingTimeToLive
    target = HostPairingTarget()
