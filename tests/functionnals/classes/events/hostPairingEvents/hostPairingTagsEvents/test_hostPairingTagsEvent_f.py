"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingTagsEvent
    target = HostPairingTarget()
