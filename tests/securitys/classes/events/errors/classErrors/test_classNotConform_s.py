"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_classNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassNotConform
    target = MainClassTarget()
