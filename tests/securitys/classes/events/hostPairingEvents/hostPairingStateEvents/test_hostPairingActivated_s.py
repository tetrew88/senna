"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingActivated
    target = HostPairingTarget()
