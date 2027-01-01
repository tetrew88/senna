"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.hostPairingTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingTagsError
    target = HostPairingTarget()
