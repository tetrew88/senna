"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingLifeCycleErrors.failedUpdateHostPairingTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHostPairingTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHostPairingTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHostPairingTimeToLive
    target = HostPairingTarget()
