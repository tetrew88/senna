"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedChangeHostPairingPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHostPairingPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHostPairingPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHostPairingPriority
    target = HostPairingTarget()
