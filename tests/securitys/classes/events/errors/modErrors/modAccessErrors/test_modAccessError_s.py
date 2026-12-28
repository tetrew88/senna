"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.modAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModAccessError
    target = ModTarget()
