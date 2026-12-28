"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModReadOnlyError
    target = ModTarget()
