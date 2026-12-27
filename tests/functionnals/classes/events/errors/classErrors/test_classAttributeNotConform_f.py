"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_classAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassAttributeNotConform
    target = MainClassTarget()
