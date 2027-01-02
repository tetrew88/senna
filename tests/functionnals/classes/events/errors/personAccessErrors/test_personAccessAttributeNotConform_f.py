"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessAttributeNotConform
    target = PersonAccessTarget()
