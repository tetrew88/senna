"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModInactiveError
    target = ModTarget()
