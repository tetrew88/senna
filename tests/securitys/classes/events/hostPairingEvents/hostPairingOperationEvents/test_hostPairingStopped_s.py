"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingStopped
    target = HostPairingTarget()
