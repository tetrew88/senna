"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingModificationDenied
    target = HostPairingTarget()
