"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingExtraDataUpdated
    target = HostPairingTarget()
