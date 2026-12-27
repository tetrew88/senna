"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_classNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassNotConform
    target = MainClassTarget()
