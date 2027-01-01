"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingStateErrors.failedCheckHostPairingConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHostPairingConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHostPairingConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHostPairingConformity
    target = HostPairingTarget()
