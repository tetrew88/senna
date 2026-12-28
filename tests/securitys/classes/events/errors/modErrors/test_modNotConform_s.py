"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_modNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModNotConform
    target = ModTarget()
