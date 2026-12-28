"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModActiveError
    target = ModTarget()
