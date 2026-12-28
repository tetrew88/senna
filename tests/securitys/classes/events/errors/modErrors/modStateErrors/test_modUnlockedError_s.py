"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.modUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModUnlockedError
    target = ModTarget()
