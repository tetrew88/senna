"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingConformityChecked
    target = HostPairingTarget()
