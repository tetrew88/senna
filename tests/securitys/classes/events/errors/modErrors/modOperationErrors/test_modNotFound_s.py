"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.modNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_modNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModNotFound
    target = ModTarget()
