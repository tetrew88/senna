"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingAttributeNotConform
    target = HostPairingTarget()
