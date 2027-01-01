"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingTagsErrors.hostPairingTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingTagsError
    target = HostPairingTarget()
