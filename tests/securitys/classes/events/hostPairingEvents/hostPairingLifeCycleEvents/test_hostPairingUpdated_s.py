"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingUpdated
    target = HostPairingTarget()
