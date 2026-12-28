"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModStateError
    target = ModTarget()
