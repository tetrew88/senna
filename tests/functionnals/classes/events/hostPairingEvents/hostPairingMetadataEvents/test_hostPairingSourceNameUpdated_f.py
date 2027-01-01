"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingSourceNameUpdated
    target = HostPairingTarget()
