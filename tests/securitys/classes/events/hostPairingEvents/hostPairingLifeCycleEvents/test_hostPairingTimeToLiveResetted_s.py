"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingTimeToLiveResetted
    target = HostPairingTarget()
