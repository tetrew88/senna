"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_classAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassAttributeNotConform
    target = MainClassTarget()
