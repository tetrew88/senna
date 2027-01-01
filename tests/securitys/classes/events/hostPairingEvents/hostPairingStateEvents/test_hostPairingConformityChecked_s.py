"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingConformityChecked
    target = HostPairingTarget()
