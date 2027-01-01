"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingActivated
    target = HostPairingTarget()
