"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingDescriptionUpdated
    target = HostPairingTarget()
