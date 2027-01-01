"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingTagRemoved
    target = HostPairingTarget()
