"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingIdentityUpdated
    target = HostPairingTarget()
