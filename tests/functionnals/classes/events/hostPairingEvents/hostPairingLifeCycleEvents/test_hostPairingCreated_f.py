"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingCreated
    target = HostPairingTarget()
