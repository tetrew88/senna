"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingCreated
    target = HostPairingTarget()
