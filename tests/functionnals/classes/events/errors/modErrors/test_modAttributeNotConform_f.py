"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_modAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModAttributeNotConform
    target = ModTarget()
