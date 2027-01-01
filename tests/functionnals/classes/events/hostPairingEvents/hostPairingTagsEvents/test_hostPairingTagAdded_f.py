"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingTagAdded
    target = HostPairingTarget()
