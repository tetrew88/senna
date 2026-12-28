"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.modAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModAccessError
    target = ModTarget()
