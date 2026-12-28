"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.modNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_modNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModNotFound
    target = ModTarget()
