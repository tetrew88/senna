"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedCheckHostPairingConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHostPairingConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHostPairingConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHostPairingConformity
    target = HostPairingTarget()
