"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingUpdated
    target = HostPairingTarget()
