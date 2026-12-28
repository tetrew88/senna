"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.modAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_modAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModAccessDenied
    target = ModTarget()
