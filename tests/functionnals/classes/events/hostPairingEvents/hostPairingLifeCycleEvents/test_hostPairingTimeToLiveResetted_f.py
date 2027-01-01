"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingTimeToLiveResetted
    target = HostPairingTarget()
