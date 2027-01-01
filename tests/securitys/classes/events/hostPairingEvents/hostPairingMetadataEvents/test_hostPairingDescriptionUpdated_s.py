"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingDescriptionUpdated
    target = HostPairingTarget()
