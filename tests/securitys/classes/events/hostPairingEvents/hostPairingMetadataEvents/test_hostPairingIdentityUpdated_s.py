"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingIdentityUpdated
    target = HostPairingTarget()
