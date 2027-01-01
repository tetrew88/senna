"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingTagsUpdated
    target = HostPairingTarget()
