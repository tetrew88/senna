"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingStopped
    target = HostPairingTarget()
