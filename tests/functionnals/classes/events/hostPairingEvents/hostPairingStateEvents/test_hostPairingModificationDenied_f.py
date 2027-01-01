"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingModificationDenied
    target = HostPairingTarget()
