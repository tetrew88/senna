"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModUnlockedError
    target = ModTarget()
