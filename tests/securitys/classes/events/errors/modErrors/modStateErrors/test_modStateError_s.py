"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModStateError
    target = ModTarget()
