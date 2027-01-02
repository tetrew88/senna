"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAttributeNotConform
    target = PersonTarget()
