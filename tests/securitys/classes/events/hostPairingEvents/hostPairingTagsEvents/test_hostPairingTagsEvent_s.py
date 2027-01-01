"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingTagsEvent
    target = HostPairingTarget()
