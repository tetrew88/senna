"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingNotConform
    target = HostPairingTarget()
