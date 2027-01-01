"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingTimeToLiveUpdated
    target = HostPairingTarget()
