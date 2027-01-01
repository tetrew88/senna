"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingDisabled
    target = HostPairingTarget()
