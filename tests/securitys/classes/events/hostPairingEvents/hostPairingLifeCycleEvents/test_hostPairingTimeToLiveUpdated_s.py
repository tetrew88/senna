"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingTimeToLiveUpdated
    target = HostPairingTarget()
