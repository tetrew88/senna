"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModInactiveError
    target = ModTarget()
