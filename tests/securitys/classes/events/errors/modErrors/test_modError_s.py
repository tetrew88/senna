"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModError
    target = ModTarget()
