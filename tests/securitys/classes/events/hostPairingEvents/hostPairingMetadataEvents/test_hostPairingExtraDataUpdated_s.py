"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingExtraDataUpdated
    target = HostPairingTarget()
