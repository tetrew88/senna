"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerAttributeNotConform
    target = ElementManagerTarget()