"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingTagsUpdated
    target = HostPairingTarget()
