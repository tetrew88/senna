"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingSourceNameUpdated
    target = HostPairingTarget()
