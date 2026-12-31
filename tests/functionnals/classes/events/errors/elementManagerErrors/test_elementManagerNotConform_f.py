"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerNotConform
    target = ElementManagerTarget()