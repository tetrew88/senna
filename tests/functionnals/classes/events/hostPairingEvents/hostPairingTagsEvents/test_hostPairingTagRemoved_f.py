"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingTagRemoved
    target = HostPairingTarget()
