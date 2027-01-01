"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingTagAdded
    target = HostPairingTarget()
