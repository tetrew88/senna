"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingDisabled
    target = HostPairingTarget()
