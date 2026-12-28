"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModReadOnlyError
    target = ModTarget()
