"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPairingAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPairingAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPairingAttributeNotConform
    target = HostPairingTarget()
