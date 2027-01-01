"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedChangeHostPairingPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeHostPairingPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeHostPairingPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeHostPairingPriority
    target = HostPairingTarget()
