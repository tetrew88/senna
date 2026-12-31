"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerAttributeNotConform
    target = ElementManagerTarget()