"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModActiveError
    target = ModTarget()
