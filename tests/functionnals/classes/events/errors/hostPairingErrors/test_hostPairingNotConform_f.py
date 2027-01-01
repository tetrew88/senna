"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostPairingErrors.hostPairingNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPairingNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPairingNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPairingNotConform
    target = HostPairingTarget()
