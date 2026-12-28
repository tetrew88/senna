"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModError
    target = ModTarget()
